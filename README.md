# FastAPI MVC 示例项目

一个使用 MVC (Model-View-Controller) 架构的 FastAPI 应用示例。

## 项目结构

```
my-first-fastapi/
├── app/                      # 应用主目录
│   ├── __init__.py
│   ├── main.py              # FastAPI 应用配置
│   ├── models/              # Model 层 - 数据模型
│   │   ├── __init__.py
│   │   └── response_model.py
│   ├── views/               # View 层 - 视图模板
│   │   ├── __init__.py
│   │   └── templates.py
│   ├── controllers/         # Controller 层 - 路由和业务逻辑
│   │   ├── __init__.py
│   │   ├── api_controller.py    # API 接口控制器
│   │   └── page_controller.py   # 页面控制器
│   └── utils/               # 工具模块
│       ├── __init__.py
│       └── script.py
├── main.py                  # 服务启动入口
├── pyproject.toml           # 项目依赖配置
└── README.md                # 项目说明
```

## MVC 架构说明

### Model (模型层)
- 位置: `app/models/`
- 职责: 定义数据结构和数据模型
- 使用 Pydantic 定义数据验证和序列化

### View (视图层)
- 位置: `app/views/`
- 职责: 定义用户界面和模板
- 包含 HTML 模板和页面内容

### Controller (控制器层)
- 位置: `app/controllers/`
- 职责: 处理请求路由和业务逻辑
- 连接 Model 和 View，处理用户交互

## 快速开始

### 安装依赖

```bash
uv sync
```

### 启动服务

方式一（推荐）：
```bash
uv run python main.py
```

方式二：
```bash
python main.py
```

服务将在 http://localhost:8000 启动

### 访问应用

- 主页: http://localhost:8000
- API 接口: http://localhost:8000/api/hello?name=你的名字
- API 文档: http://localhost:8000/docs

## API 接口

### GET /api/hello

问候 API 接口

**参数:**
- `name` (可选): 要问候的名字，默认为 "World"

**响应示例:**
```json
{
  "message": "Hello, World!",
  "status": "success"
}
```

## 技术栈

- **FastAPI**: 现代化的 Web 框架
- **Pydantic**: 数据验证和序列化
- **Uvicorn**: 高性能 ASGI 服务器
- **UV**: 快速的 Python 包管理工具
