"""
服务启动入口
使用 uvicorn 启动 FastAPI 应用
"""
import uvicorn


def main():
    """
    启动 FastAPI 服务
    """
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # 开发模式，代码改动自动重载
    )


if __name__ == "__main__":
    main()
