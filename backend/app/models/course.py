"""课程模型"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Course(Base):
    """课程信息表"""
    __tablename__ = "course"

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_no = Column(String(20), unique=True, nullable=False, index=True, comment="课程编号")
    course_name = Column(String(100), nullable=False, comment="课程名称")
    credit = Column(Float, nullable=False, default=0, comment="学分")
    semester = Column(String(20), nullable=True, comment="学期")
    teacher_id = Column(Integer, ForeignKey("teacher.id"), nullable=True, comment="任课教师ID")
    description = Column(Text, nullable=True, comment="课程描述")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), comment="创建时间")
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc),
                        onupdate=lambda: datetime.now(timezone.utc), comment="更新时间")

    # 关系
    teacher = relationship("Teacher", back_populates="courses", lazy="joined")

    def __repr__(self):
        return f"<Course(id={self.id}, course_no='{self.course_no}', course_name='{self.course_name}')>"
