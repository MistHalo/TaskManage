# 测试API服务
import http.server
import socketserver
import json
from datetime import datetime

PORT = 8000

class TestHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/tasks':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            tasks = [
                {
                    'id': 1,
                    'title': '测试任务',
                    'status': 'todo',
                    'priority': 'high',
                    'created_at': datetime.now().isoformat()
                }
            ]
            self.wfile.write(json.dumps(tasks).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        if self.path == '/chat':
            self.send_response(200)
            self.send_header('Content-type', 'text/event-stream')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # 模拟SSE响应
            responses = [
                json.dumps({'type': 'thinking', 'content': 'Agent正在思考...'}),
                json.dumps({'type': 'response', 'content': '已创建任务：修复登录bug'})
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

print('启动测试服务器...')
print(f'服务地址: http://localhost:{PORT}')

with socketserver.TCPServer(('', PORT), TestHandler) as httpd:
    print('服务器已启动，按 Ctrl+C 停止')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('服务器已停止')