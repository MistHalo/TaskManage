from flask import Flask, request, jsonify, Response
from flask_cors import CORS
from flask_sock import Sock
from models import db, Task
from websocket_manager import websocket_manager
import asyncio
import json
import re

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
CORS(app)
sock = Sock(app)
db.init_app(app)

# 初始化数据库
with app.app_context():
    db.create_all()

# 任务CRUD API
@app.route('/tasks', methods=['POST'])
async def create_task():
    data = request.json
    task = Task(
        title=data.get('title'),
        description=data.get('description'),
        status=data.get('status', 'todo'),
        priority=data.get('priority', 'medium')
    )
    db.session.add(task)
    db.session.commit()
    
    # 广播任务创建事件
    await websocket_manager.broadcast({
        'type': 'task_created',
        'task': task.to_dict()
    })
    
    return jsonify(task.to_dict()), 201

@app.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks])

@app.route('/tasks/<int:task_id>', methods=['PATCH'])
async def update_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    data = request.json
    if 'title' in data:
        task.title = data['title']
    if 'description' in data:
        task.description = data['description']
    if 'status' in data:
        task.status = data['status']
    if 'priority' in data:
        task.priority = data['priority']
    
    db.session.commit()
    
    # 广播任务更新事件
    await websocket_manager.broadcast({
        'type': 'task_updated',
        'task': task.to_dict()
    })
    
    return jsonify(task.to_dict())

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
async def delete_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    db.session.delete(task)
    db.session.commit()
    
    # 广播任务删除事件
    await websocket_manager.broadcast({
        'type': 'task_deleted',
        'task_id': task_id
    })
    
    return jsonify({'message': 'Task deleted'})

# 聊天+Agent功能
@app.route('/chat', methods=['POST'])
def chat():
    message = request.json.get('message', '')
    
    def generate_response():
        # 流式响应
        yield json.dumps({'type': 'thinking', 'content': 'Agent正在思考...'}) + '\n'
        
        # 模拟思考时间
        import time
        time.sleep(1)
        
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
                
                # 创建任务
                task = Task(title=title, priority=priority)
                db.session.add(task)
                db.session.commit()
                
                # 广播任务创建事件
                asyncio.run(websocket_manager.broadcast({
                    'type': 'task_created',
                    'task': task.to_dict()
                }))
                
                yield json.dumps({'type': 'tool_call', 'content': f'Agent正在创建任务: {title}'}) + '\n'
                time.sleep(1)
                yield json.dumps({'type': 'response', 'content': f'已创建任务: {title}'}) + '\n'
            else:
                yield json.dumps({'type': 'response', 'content': '请提供任务标题'}) + '\n'
        elif '列出任务' in message:
            tasks = Task.query.all()
            task_list = [task.to_dict() for task in tasks]
            yield json.dumps({'type': 'tool_call', 'content': 'Agent正在列出任务'}) + '\n'
            time.sleep(1)
            if task_list:
                task_str = '\n'.join([f"- {task['title']} ({task['status']}, {task['priority']})" for task in task_list])
                yield json.dumps({'type': 'response', 'content': f'当前任务列表:\n{task_str}'}) + '\n'
            else:
                yield json.dumps({'type': 'response', 'content': '暂无任务'}) + '\n'
        elif '完成任务' in message:
            # 提取任务标题
            match = re.search(r'完成任务(.*)', message)
            if match:
                title = match.group(1).strip()
                task = Task.query.filter_by(title=title).first()
                if task:
                    task.status = 'done'
                    db.session.commit()
                    
                    # 广播任务更新事件
                    asyncio.run(websocket_manager.broadcast({
                        'type': 'task_updated',
                        'task': task.to_dict()
                    }))
                    
                    yield json.dumps({'type': 'tool_call', 'content': f'Agent正在完成任务: {title}'}) + '\n'
                    time.sleep(1)
                    yield json.dumps({'type': 'response', 'content': f'已完成任务: {title}'}) + '\n'
                else:
                    yield json.dumps({'type': 'response', 'content': f'任务 "{title}" 不存在'}) + '\n'
            else:
                yield json.dumps({'type': 'response', 'content': '请提供任务标题'}) + '\n'
        else:
            # Mock文本回复
            yield json.dumps({'type': 'response', 'content': f'我收到了你的消息: {message}'}) + '\n'
    
    return Response(generate_response(), content_type='text/event-stream')

# WebSocket路由
@sock.route('/ws')
async def websocket_endpoint(ws):
    await websocket_manager.connect(ws)
    
    try:
        while True:
            message = await ws.receive()
            # 可以处理客户端发送的消息
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await websocket_manager.disconnect(ws)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
