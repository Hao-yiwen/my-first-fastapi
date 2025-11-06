"""
Page Controller - 页面控制器
处理页面路由
"""
from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from app.views import get_index_html
from app.utils import add

router = APIRouter(tags=["Pages"])

print(add(1,2))

@router.get("/", response_class=HTMLResponse)
async def index() -> str:
    """
    返回主页
    """
    return get_index_html()
