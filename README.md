<<<<<<< HEAD
# 任务管理系统

## 项目结构

- `backend/` - Python后端服务
- `flutter_app/` - Flutter前端应用

## 功能特性

### 后端（Python）
1. **任务CRUD** - POST /tasks / GET /tasks / PATCH /tasks/:id / DELETE /tasks/:id
   - 字段：title, description, status (todo/in_progress/done), priority (high/medium/low), created_at

2. **聊天+Agent** - POST /chat SSE流式响应
   - 内置Mock LLM，按关键词匹配意图调用工具
   - "创建任务 XXX" → create_task 写入数据库
   - "列出任务" → list_tasks
   - "完成任务 XXX" → update_task
   - 其他 → mock文本回复

3. **WebSocket通知** - 任务变更时广播事件，客户端实时刷新

### 客户端（Flutter）
1. **双面板布局** - 左侧聊天面板 | 右侧任务看板
2. **聊天面板** - Agent回复流式渲染；工具调用过程可视化
3. **任务看板** - 任务卡片支持拖拽改状态；支持新建、编辑、删除；通过WebSocket实时更新

## 快速开始

### 后端服务

1. 安装依赖
   ```bash
   pip install -r requirements.txt
   ```

2. 启动服务
   ```bash
   python app.py
   ```
   服务将在 http://localhost:5000 运行

### Flutter客户端

1. 安装依赖
   ```bash
   flutter pub get
   ```

2. 运行应用
   ```bash
   flutter run
   ```

### Docker Compose（一键启动）

```bash
docker-compose up --build
```

## 测试场景

1. 在聊天面板输入："创建高优先级任务：修复登录bug"
2. Agent会回复"已创建"
3. 右侧任务看板会实时出现任务卡片
4. 可以拖拽任务卡片来改变状态
5. 输入"列出任务"查看所有任务
6. 输入"完成任务 修复登录bug"来完成任务
=======
# TaskManage
面试题任务管理端和服务端
>>>>>>> 0ec8a8039e71438deb28db692769e6a0fad79ac7
