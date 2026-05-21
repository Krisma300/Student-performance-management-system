"""学生相关 Pydantic 模式"""

from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, Field


class StudentCreate(BaseModel):
    """创建学生"""
    student_no: str = Field(..., min_length=1, max_length=20, description="学号")
    name: str = Field(..., min_length=1, max_length=50, description="姓名")
    gender: Optional[str] = Field(None, pattern="^(男|女)$")
    age: Optional[int] = Field(None, ge=1, le=150)
    phone: Optional[str] = None
    email: Optional[str] = None
    class_id: Optional[int] = None
    enrollment_date: Optional[date] = None
    username: Optional[str] = Field(None, description="关联登录账号(可选)")
    password: Optional[str] = Field(None, description="关联登录密码(可选)")


class StudentUpdate(BaseModel):
    """更新学生"""
    name: Optional[str] = None
    gender: Optional[str] = Field(None, pattern="^(男|女)$")
    age: Optional[int] = Field(None, ge=1, le=150)
    phone: Optional[str] = None
    email: Optional[str] = None
    class_id: Optional[int] = None
    enrollment_date: Optional[date] = None


class StudentOut(BaseModel):
    """学生输出"""
    id: int
    student_no: str
    name: str
    gender: Optional[str] = None
    age: Optional[int] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    class_id: Optional[int] = None
    enrollment_date: Optional[date] = None
    created_at: Optional[datetime] = None
    class_name: Optional[str] = None

    class Config:
        from_attributes = True


class StudentQuery(BaseModel):
    """学生查询参数"""
    keyword: Optional[str] = Field(None, description="搜索关键词(学号/姓名)")
    class_id: Optional[int] = Field(None, description="班级ID筛选")
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=10, ge=1, le=100)
