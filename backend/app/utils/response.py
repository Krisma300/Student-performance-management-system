"""统一响应格式"""

from typing import Any, Optional, Generic, TypeVar
from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """统一 API 响应"""
    success: bool = True
    message: str = "操作成功"
    data: Optional[T] = None


class PageResult(BaseModel, Generic[T]):
    """分页响应"""
    items: list[T] = []
    total: int = 0
    page: int = 1
    page_size: int = 10
    total_pages: int = 0


def success(data: Any = None, message: str = "操作成功") -> dict:
    """成功响应"""
    return {"success": True, "message": message, "data": data}


def error(message: str = "操作失败", data: Any = None) -> dict:
    """失败响应"""
    return {"success": False, "message": message, "data": data}


def paginated(
    items: list, total: int, page: int, page_size: int, message: str = "查询成功"
) -> dict:
    """分页响应"""
    total_pages = (total + page_size - 1) // page_size if page_size > 0 else 0
    return {
        "success": True,
        "message": message,
        "data": {
            "items": items,
            "total": total,
            "page": page,
            "page_size": page_size,
            "total_pages": total_pages,
        },
    }
