"""
API Controller - API 接口控制器
处理 API 相关的业务逻辑
"""
from fastapi import APIRouter, Query
from app.models import HelloResponse

router = APIRouter(prefix="/api", tags=["API"])


@router.get("/hello", response_model=HelloResponse)
async def hello_api(
    name: str = Query(default="World", description="要问候的名字")
) -> HelloResponse:
    """
    简单的问候 API 接口

    参数:
        name: 要问候的名字，默认为 'World'

    返回:
        HelloResponse: 包含问候消息和状态
    """
    return HelloResponse(
        message=f"Hello, {name}!",
        status="success"
    )
