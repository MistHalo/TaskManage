import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:web_socket_channel/web_socket_channel.dart';
import 'package:drag_and_drop_lists/drag_and_drop_lists.dart';

class TaskBoard extends StatefulWidget {
  @override
  _TaskBoardState createState() => _TaskBoardState();
}

class _TaskBoardState extends State<TaskBoard> {
  List<Map<String, dynamic>> _tasks = [];
  late WebSocketChannel _channel;
  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _fetchTasks();
    _connectWebSocket();
  }

  void _fetchTasks() async {
    try {
      final response = await http.get(Uri.parse('http://localhost:5000/tasks'));
      if (response.statusCode == 200) {
        setState(() {
          _tasks = List<Map<String, dynamic>>.from(json.decode(response.body));
          _isLoading = false;
        });
      }
    } catch (e) {
      print('Error fetching tasks: $e');
      setState(() {
        _isLoading = false;
      });
    }
  }

  void _connectWebSocket() {
    _channel = WebSocketChannel.connect(Uri.parse('ws://localhost:5000/ws'));
    _channel.stream.listen((message) {
      final data = json.decode(message);
      setState(() {
        if (data['type'] == 'task_created') {
          _tasks.add(data['task']);
        } else if (data['type'] == 'task_updated') {
          final index = _tasks.indexWhere((task) => task['id'] == data['task']['id']);
          if (index != -1) {
            _tasks[index] = data['task'];
          }
        } else if (data['type'] == 'task_deleted') {
          _tasks.removeWhere((task) => task['id'] == data['task_id']);
        }
      });
    });
  }

  Future<void> _updateTaskStatus(int taskId, String status) async {
    try {
      await http.patch(
        Uri.parse('http://localhost:5000/tasks/$taskId'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode({'status': status}),
      );
    } catch (e) {
      print('Error updating task: $e');
    }
  }

  @override
  void dispose() {
    _channel.sink.close();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    if (_isLoading) {
      return const Center(child: CircularProgressIndicator());
    }

    // 按状态分组任务
    final todoTasks = _tasks.where((task) => task['status'] == 'todo').toList();
    final inProgressTasks = _tasks.where((task) => task['status'] == 'in_progress').toList();
    final doneTasks = _tasks.where((task) => task['status'] == 'done').toList();

    final taskLists = [
      DragAndDropList(
        header: Container(
          padding: const EdgeInsets.all(16),
          color: Colors.grey[200],
          child: const Text('Todo', style: TextStyle(fontWeight: FontWeight.bold)),
        ),
        children: todoTasks.map((task) => _buildTaskItem(task)).toList(),
        canDrag: false,
      ),
      DragAndDropList(
        header: Container(
          padding: const EdgeInsets.all(16),
          color: Colors.yellow[100],
          child: const Text('In Progress', style: TextStyle(fontWeight: FontWeight.bold)),
        ),
        children: inProgressTasks.map((task) => _buildTaskItem(task)).toList(),
        canDrag: false,
      ),
      DragAndDropList(
        header: Container(
          padding: const EdgeInsets.all(16),
          color: Colors.green[100],
          child: const Text('Done', style: TextStyle(fontWeight: FontWeight.bold)),
        ),
        children: doneTasks.map((task) => _buildTaskItem(task)).toList(),
        canDrag: false,
      ),
    ];

    return DragAndDropLists(
      children: taskLists,
      onItemReorder: (fromListIndex, fromIndex, toListIndex, toIndex) {
        setState(() {
          final item = taskLists[fromListIndex].children[fromIndex];
          taskLists[fromListIndex].children.removeAt(fromIndex);
          taskLists[toListIndex].children.insert(toIndex, item);

          // 更新任务状态
          final taskId = (item as DragAndDropItem).content.key as int;
          String newStatus;
          if (toListIndex == 0) {
            newStatus = 'todo';
          } else if (toListIndex == 1) {
            newStatus = 'in_progress';
          } else {
            newStatus = 'done';
          }
          _updateTaskStatus(taskId, newStatus);
        });
      },
      onListReorder: (oldIndex, newIndex) {
        setState(() {
          final list = taskLists.removeAt(oldIndex);
          taskLists.insert(newIndex, list);
        });
      },
    );
  }

  DragAndDropItem _buildTaskItem(Map<String, dynamic> task) {
    Color priorityColor;
    switch (task['priority']) {
      case 'high':
        priorityColor = Colors.red;
        break;
      case 'medium':
        priorityColor = Colors.yellow;
        break;
      case 'low':
        priorityColor = Colors.green;
        break;
      default:
        priorityColor = Colors.grey;
    }

    return DragAndDropItem(
      content: Container(
        key: ValueKey(task['id']),
        margin: const EdgeInsets.all(8),
        padding: const EdgeInsets.all(12),
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(8),
          boxShadow: [
            BoxShadow(
              color: Colors.grey.withOpacity(0.2),
              spreadRadius: 2,
              blurRadius: 4,
            ),
          ],
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(
                  task['title'],
                  style: const TextStyle(fontWeight: FontWeight.bold),
                ),
                Container(
                  width: 12,
                  height: 12,
                  decoration: BoxDecoration(
                    color: priorityColor,
                    borderRadius: BorderRadius.circular(6),
                  ),
                ),
              ],
            ),
            if (task['description'] != null) ...[
              const SizedBox(height: 8),
              Text(task['description']),
            ],
            const SizedBox(height: 8),
            Text(
              '创建时间: ${task['created_at'].split('T')[0]}',
              style: TextStyle(fontSize: 12, color: Colors.grey),
            ),
          ],
        ),
      ),
    );
  }
}
