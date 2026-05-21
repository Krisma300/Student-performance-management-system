"""学生模型"""

from datetime import datetime, date, timezone
from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Student(Base):
    """学生信息表"""
    __tablename__ = "student"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("sys_user.id"), nullable=True, comment="关联用户ID")
    student_no = Column(String(20), unique=True, nullable=False, index=True, comment="学号")
    name = Column(String(50), nullable=False, comment="姓名")
    gender = Column(String(4), nullable=True, comment="性别")
    age = Column(Integer, nullable=True, comment="年龄")
    phone = Column(String(20), nullable=True, comment="手机号")
    email = Column(String(100), nullable=True, comment="邮箱")
    class_id = Column(Integer, ForeignKey("class_info.id"), nullable=True, comment="班级ID")
    enrollment_date = Column(Date, nullable=True, comment="入学时间")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), comment="创建时间")
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc),
                        onupdate=lambda: datetime.now(timezone.utc), comment="更新时间")

    # 关系
    class_info = relationship("ClassInfo", lazy="joined")
    user = relationship("User", lazy="joined")

    def __repr__(self):
        return f"<Student(id={self.id}, student_no='{self.student_no}', name='{self.name}')>"
