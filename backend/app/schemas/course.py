"""课程相关 Pydantic 模式"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class CourseCreate(BaseModel):
    """创建课程"""
    course_no: str = Field(..., min_length=1, max_length=20, description="课程编号")
    course_name: str = Field(..., min_length=1, max_length=100, description="课程名称")
    credit: float = Field(..., ge=0, le=20, description="学分")
    semester: Optional[str] = None
    teacher_id: Optional[int] = None
    description: Optional[str] = None


class CourseUpdate(BaseModel):
    """更新课程"""
    course_name: Optional[str] = None
    credit: Optional[float] = Field(None, ge=0, le=20)
    semester: Optional[str] = None
    teacher_id: Optional[int] = None
    description: Optional[str] = None


class CourseOut(BaseModel):
    """课程输出"""
    id: int
    course_no: str
    course_name: str
    credit: float
    semester: Optional[str] = None
    teacher_id: Optional[int] = None
    teacher_name: Optional[str] = None
    description: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
