"""选课模型"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, UniqueConstraint
from app.database import Base


class Enrollment(Base):
    """选课信息表"""
    __tablename__ = "enrollment"
    __table_args__ = (
        UniqueConstraint("student_id", "course_id", name="uq_enrollment_student_course"),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("student.id", ondelete="CASCADE"),
                        nullable=False, index=True, comment="学生ID")
    course_id = Column(Integer, ForeignKey("course.id", ondelete="CASCADE"),
                       nullable=False, index=True, comment="课程ID")
    semester = Column(String(20), nullable=True, comment="学期")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), comment="创建时间")

    def __repr__(self):
        return f"<Enrollment(student_id={self.student_id}, course_id={self.course_id})>"
