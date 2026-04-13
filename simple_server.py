# 简化版后端服务
# 使用Python内置的http.server模块模拟API

import http.server
import socketserver
import json
from datetime import datetime

PORT = 8000

# 模拟任务数据
tasks = [
    {
        'id': 1,
        'title': '测试任务1',
        'description': '这是一个测试任务',
        'status': 'todo',
        'priority': 'medium',
        'created_at': datetime.utcnow().isoformat()
    }
]

class SimpleHTTPRequestHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/tasks':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(tasks).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        if self.path == '/tasks':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            task_data = json.loads(post_data)
            
            new_task = {
                'id': len(tasks) + 1,
                'title': task_data.get('title', ''),
                'description': task_data.get('description', ''),
                'status': task_data.get('status', 'todo'),
                'priority': task_data.get('priority', 'medium'),
                'created_at': datetime.utcnow().isoformat()
            }
            tasks.append(new_task)
            
            self.send_response(201)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(new_task).encode())
        elif self.path == '/chat':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            chat_data = json.loads(post_data)
            message = chat_data.get('message', '')
            
            self.send_response(200)
            self.send_header('Content-type', 'text/event-stream')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # 模拟SSE响应
            responses = [
                json.dumps({'type': 'thinking', 'content': 'Agent正在思考...'}),
                json.dumps({'type': 'tool_call', 'content': 'Agent正在处理...'}),
                json.dumps({'type': 'response', 'content': f'我收到了你的消息: {message}'})
            ]
            
            for response in responses:
                self.wfile.write((response + '\n').encode())
                self.wfile.flush()
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_PATCH(self):
        if self.path.startswith('/tasks/'):
            task_id = int(self.path.split('/')[-1])
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            update_data = json.loads(post_data)
            
            for task in tasks:
                if task['id'] == task_id:
                    task.update(update_data)
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(json.dumps(task).encode())
                    return
            
            self.send_response(404)
            self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_DELETE(self):
        if self.path.startswith('/tasks/'):
            task_id = int(self.path.split('/')[-1])
            global tasks
            tasks = [task for task in tasks if task['id'] != task_id]
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({'message': 'Task deleted'}).encode())
        else:
            self.send_response(404)
            self.end_headers()

def main():
    with socketserver.TCPServer(('', PORT), SimpleHTTPRequestHandler) as httpd:
        print(f'Server running at http://localhost:{PORT}')
        print('API endpoints:')
        print('GET /tasks - Get all tasks')
        print('POST /tasks - Create a new task')
        print('PATCH /tasks/:id - Update a task')
        print('DELETE /tasks/:id - Delete a task')
        print('POST /chat - Chat with Agent')
        httpd.serve_forever()

if __name__ == '__main__':
    main()
