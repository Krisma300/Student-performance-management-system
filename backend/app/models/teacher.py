"""教师模型"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Teacher(Base):
    """教师信息表"""
    __tablename__ = "teacher"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("sys_user.id"), nullable=True, comment="关联用户ID")
    teacher_no = Column(String(20), unique=True, nullable=False, index=True, comment="工号")
    name = Column(String(50), nullable=False, comment="姓名")
    title = Column(String(50), nullable=True, comment="职称")
    phone = Column(String(20), nullable=True, comment="手机号")
    email = Column(String(100), nullable=True, comment="邮箱")
    department = Column(String(100), nullable=True, comment="所属学院")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), comment="创建时间")
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc),
                        onupdate=lambda: datetime.now(timezone.utc), comment="更新时间")

    # 关系
    user = relationship("User", lazy="joined")
    courses = relationship("Course", back_populates="teacher", lazy="select")

    def __repr__(self):
        return f"<Teacher(id={self.id}, teacher_no='{self.teacher_no}', name='{self.name}')>"
