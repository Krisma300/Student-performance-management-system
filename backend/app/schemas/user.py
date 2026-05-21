"""用户相关 Pydantic 模式"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    """登录请求"""
    username: str = Field(..., min_length=1, max_length=50, description="用户名")
    password: str = Field(..., min_length=1, max_length=128, description="密码")


class LoginResponse(BaseModel):
    """登录响应"""
    access_token: str
    token_type: str = "bearer"
    user_id: int
    username: str
    real_name: str
    role: str
    avatar: Optional[str] = None


class ChangePasswordRequest(BaseModel):
    """修改密码请求"""
    old_password: str = Field(..., min_length=1, description="旧密码")
    new_password: str = Field(..., min_length=6, max_length=128, description="新密码")


class UserCreate(BaseModel):
    """创建用户"""
    username: str = Field(..., min_length=1, max_length=50)
    password: str = Field(..., min_length=6, max_length=128)
    real_name: str = Field(..., min_length=1, max_length=50)
    role: str = Field(default="student", pattern="^(admin|teacher|student)$")
    phone: Optional[str] = None
    email: Optional[str] = None


class UserUpdate(BaseModel):
    """更新用户"""
    real_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    avatar: Optional[str] = None
    status: Optional[int] = Field(None, ge=0, le=1)


class UserOut(BaseModel):
    """用户输出"""
    id: int
    username: str
    real_name: str
    role: str
    avatar: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    status: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
