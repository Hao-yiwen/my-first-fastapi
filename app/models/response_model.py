"""
Response Models - 响应数据模型
使用 Pydantic 定义 API 响应结构
"""
from pydantic import BaseModel


class HelloResponse(BaseModel):
    """
    Hello API 响应模型
    """
    message: str
    status: str

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Hello, World!",
                "status": "success"
            }
        }
