"""班级模型"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base


class ClassInfo(Base):
    """班级信息表"""
    __tablename__ = "class_info"

    id = Column(Integer, primary_key=True, autoincrement=True)
    class_name = Column(String(100), nullable=False, comment="班级名称")
    major = Column(String(100), nullable=True, comment="专业")
    department = Column(String(100), nullable=True, comment="院系")
    grade_year = Column(Integer, nullable=True, comment="年级(入学年份)")
    student_count = Column(Integer, default=0, comment="学生数")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), comment="创建时间")
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc),
                        onupdate=lambda: datetime.now(timezone.utc), comment="更新时间")

    def __repr__(self):
        return f"<ClassInfo(id={self.id}, class_name='{self.class_name}')>"
