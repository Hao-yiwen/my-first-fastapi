"""
Main Application - FastAPI 应用主文件
配置并初始化 FastAPI 应用
"""

from fastapi import FastAPI
from app.controllers import api_router, page_router


def create_app() -> FastAPI:
    """
    创建并配置 FastAPI 应用实例

    返回:
        FastAPI: 配置好的应用实例
    """
    app = FastAPI(
        title="FastAPI MVC 示例",
        description="一个使用 MVC 架构的 FastAPI 应用示例",
        version="1.0.0",
    )

    # 注册路由
    app.include_router(page_router)
    app.include_router(api_router)

    return app


# 创建应用实例
app = create_app()