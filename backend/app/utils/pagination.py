"""分页工具"""

from typing import Optional
from pydantic import BaseModel
from sqlalchemy.orm import Query


class PaginationParams(BaseModel):
    """分页参数"""
    page: int = 1
    page_size: int = 10

    class Config:
        from_attributes = True


def paginate(query: Query, page: int = 1, page_size: int = 10) -> tuple[list, int]:
    """SQLAlchemy 查询分页

    Returns:
        (items, total)
    """
    page = max(1, page)
    page_size = min(max(1, page_size), 100)
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()
    return items, total
