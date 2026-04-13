# 运行指南

## 后端服务

### 方法一：使用简化版服务（推荐）

1. 打开命令提示符（CMD）
2. 进入TaskManage目录
   ```bash
   cd e:\MyTest\TaskManage
   ```
3. 运行简化版后端服务
   ```bash
   python simple_server.py
   ```
4. 服务将在 http://localhost:5000 运行

### 方法二：使用完整版服务

1. 安装依赖
   ```bash
   pip install -r requirements.txt
   ```
2. 启动服务
   ```bash
   python app.py
   ```
3. 服务将在 http://localhost:5000 运行

## 前端应用

### 方法一：使用Flutter运行

1. 安装Flutter SDK（如果尚未安装）
   - 下载地址：https://flutter.dev/docs/get-started/install
   - 按照官方文档配置环境变量

2. 进入前端目录
   ```bash
   cd e:\MyTest\TaskManage\flutter_app
   ```

3. 安装依赖
   ```bash
   flutter pub get
   ```

4. 运行应用
   ```bash
   flutter run
   ```

### 方法二：使用Web浏览器

1. 构建Web版本
   ```bash
   flutter build web
   ```

2. 使用Python内置服务器运行
   ```bash
   cd build\web
   python -m http.server 8080
   ```

3. 在浏览器中访问 http://localhost:8080

## 测试API

### 测试任务CRUD

1. **获取所有任务**
   ```bash
   curl http://localhost:5000/tasks
   ```

2. **创建任务**
   ```bash
   curl -X POST http://localhost:5000/tasks -H "Content-Type: application/json" -d '{"title": "测试任务", "description": "这是一个测试任务", "status": "todo", "priority": "high"}'
   ```

3. **更新任务**
   ```bash
   curl -X PATCH http://localhost:5000/tasks/1 -H "Content-Type: application/json" -d '{"status": "in_progress"}'
   ```

4. **删除任务**
   ```bash
   curl -X DELETE http://localhost:5000/tasks/1
   ```

### 测试聊天功能

```bash
curl -X POST http://localhost:5000/chat -H "Content-Type: application/json" -d '{"message": "创建高优先级任务：修复登录bug"}'
```

## 可能遇到的问题及解决方案

### 1. 依赖安装失败
- **问题**：`pip install` 出现权限错误
- **解决**：使用 `pip install --user` 或创建虚拟环境

### 2. Flutter环境未安装
- **问题**：无法运行 `flutter` 命令
- **解决**：安装 Flutter SDK 并配置环境变量

### 3. 端口被占用
- **问题**：端口5000或8080已被占用
- **解决**：修改代码中的端口号或关闭占用端口的进程

### 4. CORS错误
- **问题**：前端无法访问后端API
- **解决**：简化版服务已添加CORS头，完整版服务也已配置CORS

## 项目结构

```
TaskManage/
├── simple_server.py      # 简化版后端服务
├── app.py                # 完整版后端服务
├── models.py             # 数据库模型
├── websocket_manager.py  # WebSocket管理器
├── requirements.txt      # 后端依赖
├── flutter_app/          # Flutter客户端
│   ├── lib/              # 客户端代码
│   └── pubspec.yaml      # 前端依赖
└── README.md             # 项目说明
```

## 功能测试

1. **创建任务**：在聊天面板输入 "创建高优先级任务：修复登录bug"
2. **查看任务**：在聊天面板输入 "列出任务"
3. **完成任务**：在聊天面板输入 "完成任务 修复登录bug"
4. **拖拽任务**：在任务看板中拖拽任务卡片改变状态
5. **实时更新**：观察任务变更时的实时更新效果
