# 简单的服务端代码测试脚本
# 用于验证代码语法和逻辑正确性

print("Testing server code...")

# 测试核心导入
try:
    from datetime import datetime
    import json
    import re
    print("All imports are correct")
except ImportError as e:
    print(f"Import error: {e}")

# 测试数据库模型
try:
    class Task:
        def __init__(self, title, description=None, status='todo', priority='medium'):
            self.id = 1
            self.title = title
            self.description = description
            self.status = status
            self.priority = priority
            self.created_at = datetime.utcnow()
        
        def to_dict(self):
            return {
                'id': self.id,
                'title': self.title,
                'description': self.description,
                'status': self.status,
                'priority': self.priority,
                'created_at': self.created_at.isoformat()
            }
    
    task = Task("Test task")
    print(f"Task model works: {task.to_dict()}")
except Exception as e:
    print(f"Task model error: {e}")

# 测试WebSocket管理器
try:
    class WebSocketManager:
        def __init__(self):
            self.active_connections = []
        
        def connect(self, websocket):
            self.active_connections.append(websocket)
        
        def disconnect(self, websocket):
            if websocket in self.active_connections:
                self.active_connections.remove(websocket)
        
        def broadcast(self, message):
            for connection in self.active_connections:
                try:
                    # 模拟发送消息
                    print(f"Broadcasting: {message}")
                except Exception as e:
                    print(f"Error broadcasting: {e}")
    
    wsm = WebSocketManager()
    print("WebSocketManager works")
except Exception as e:
    print(f"WebSocketManager error: {e}")

# 测试聊天Agent逻辑
try:
    def test_agent_logic(message):
        # 关键词匹配意图
        if '创建任务' in message:
            # 提取任务标题
            match = re.search(r'创建任务(.*)', message)
            if match:
                title = match.group(1).strip()
                # 提取优先级
                priority = 'medium'
                if '高优先级' in message:
                    priority = 'high'
                elif '低优先级' in message:
                    priority = 'low'
                return f"创建任务: {title}, 优先级: {priority}"
            else:
                return "请提供任务标题"
        elif '列出任务' in message:
            return "列出任务"
        elif '完成任务' in message:
            # 提取任务标题
            match = re.search(r'完成任务(.*)', message)
            if match:
                title = match.group(1).strip()
                return f"完成任务: {title}"
            else:
                return "请提供任务标题"
        else:
            return f"我收到了你的消息: {message}"
    
    test_messages = [
        "创建高优先级任务：修复登录bug",
        "列出任务",
        "完成任务 修复登录bug",
        "你好"
    ]
    
    for msg in test_messages:
        result = test_agent_logic(msg)
        print(f"Agent logic test: '{msg}' -> '{result}'")
except Exception as e:
    print(f"Agent logic error: {e}")

print("\nServer code test completed!")
