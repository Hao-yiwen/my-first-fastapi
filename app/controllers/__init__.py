"""
Controllers Package - 控制器层
处理路由和业务逻辑
"""
from .api_controller import router as api_router
from .page_controller import router as page_router

__all__ = ["api_router", "page_router"]
