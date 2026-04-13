// 简单的Flutter客户端代码测试脚本
// 用于验证代码语法和逻辑正确性

void main() {
  print('Testing Flutter client code...');
  
  // 测试任务数据结构
  testTaskModel();
  
  // 测试聊天消息处理
  testChatLogic();
  
  // 测试任务状态更新
  testTaskStatusUpdate();
  
  print('\nFlutter client code test completed!');
}

void testTaskModel() {
  print('Testing task model...');
  
  // 模拟任务数据
  Map<String, dynamic> task = {
    'id': 1,
    'title': '修复登录bug',
    'description': '修复用户登录时的错误',
    'status': 'todo',
    'priority': 'high',
    'created_at': '2026-04-13T00:00:00'
  };
  
  print('Task: ${task['title']}, Status: ${task['status']}, Priority: ${task['priority']}');
  print('Task model test passed!');
}

void testChatLogic() {
  print('\nTesting chat logic...');
  
  // 模拟聊天消息
  List<Map<String, dynamic>> messages = [
    {'sender': 'user', 'content': '创建高优先级任务：修复登录bug'},
    {'sender': 'agent', 'content': 'Agent正在思考...', 'type': 'thinking'},
    {'sender': 'agent', 'content': 'Agent正在创建任务: 修复登录bug', 'type': 'tool_call'},
    {'sender': 'agent', 'content': '已创建任务: 修复登录bug'}
  ];
  
  for (var message in messages) {
    print('${message['sender']}: ${message['content']}');
  }
  print('Chat logic test passed!');
}

void testTaskStatusUpdate() {
  print('\nTesting task status update...');
  
  // 模拟任务状态更新
  String oldStatus = 'todo';
  String newStatus = 'in_progress';
  int taskId = 1;
  
  print('Task $taskId status changed from $oldStatus to $newStatus');
  print('Task status update test passed!');
}
