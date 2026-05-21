"""成绩相关 Pydantic 模式"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class GradeCreate(BaseModel):
    """创建成绩"""
    student_id: int = Field(..., description="学生ID")
    course_id: int = Field(..., description="课程ID")
    regular_score: Optional[float] = Field(None, ge=0, le=100, description="平时成绩")
    midterm_score: Optional[float] = Field(None, ge=0, le=100, description="期中成绩")
    final_score: Optional[float] = Field(None, ge=0, le=100, description="期末成绩")
    semester: Optional[str] = None


class GradeUpdate(BaseModel):
    """更新成绩"""
    regular_score: Optional[float] = Field(None, ge=0, le=100)
    midterm_score: Optional[float] = Field(None, ge=0, le=100)
    final_score: Optional[float] = Field(None, ge=0, le=100)


class GradeOut(BaseModel):
    """成绩输出"""
    id: int
    student_id: int
    course_id: int
    student_no: Optional[str] = None
    student_name: Optional[str] = None
    course_no: Optional[str] = None
    course_name: Optional[str] = None
    regular_score: Optional[float] = None
    midterm_score: Optional[float] = None
    final_score: Optional[float] = None
    total_score: Optional[float] = None
    gpa: Optional[float] = None
    semester: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
