"""教师相关 Pydantic 模式"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class TeacherCreate(BaseModel):
    """创建教师"""
    teacher_no: str = Field(..., min_length=1, max_length=20, description="工号")
    name: str = Field(..., min_length=1, max_length=50, description="姓名")
    title: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None
    username: Optional[str] = Field(None, description="关联登录账号(可选)")
    password: Optional[str] = Field(None, description="关联登录密码(可选)")


class TeacherUpdate(BaseModel):
    """更新教师"""
    name: Optional[str] = None
    title: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None


class TeacherOut(BaseModel):
    """教师输出"""
    id: int
    teacher_no: str
    name: str
    title: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
