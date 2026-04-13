# 简单的HTTP服务器启动脚本
import http.server
import socketserver
import json
import threading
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
        'created_at': datetime.now().isoformat()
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
                'created_at': datetime.now().isoformat()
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
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

def start_server():
    with socketserver.TCPServer(('', PORT), SimpleHTTPRequestHandler) as httpd:
        print('后端服务已启动')
        print(f'服务地址: http://localhost:{PORT}')
        print('API端点:')
        print('   GET /tasks - 获取所有任务')
        print('   POST /tasks - 创建新任务')
        print('   POST /chat - 与Agent聊天')
        print('\n按 Ctrl+C 停止服务')
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\n服务已停止')

if __name__ == '__main__':
    start_server()