import 'package:flutter/material.dart';
import 'package:task_manage_app/screens/chat_panel.dart';
import 'package:task_manage_app/screens/task_board.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('任务管理系统'),
      ),
      body: Row(
        children: [
          // 左侧聊天面板
          Expanded(
            flex: 1,
            child: ChatPanel(),
          ),
          // 右侧任务看板
          Expanded(
            flex: 2,
            child: TaskBoard(),
          ),
        ],
      ),
    );
  }
}
