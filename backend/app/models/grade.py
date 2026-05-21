"""成绩模型"""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base


class Grade(Base):
    """成绩信息表"""
    __tablename__ = "grade"
    __table_args__ = (
        UniqueConstraint("student_id", "course_id", name="uq_student_course"),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("student.id", ondelete="CASCADE"),
                        nullable=False, index=True, comment="学生ID")
    course_id = Column(Integer, ForeignKey("course.id", ondelete="CASCADE"),
                       nullable=False, index=True, comment="课程ID")
    regular_score = Column(Float, nullable=True, comment="平时成绩")
    midterm_score = Column(Float, nullable=True, comment="期中成绩")
    final_score = Column(Float, nullable=True, comment="期末成绩")
    total_score = Column(Float, nullable=True, comment="总成绩(自动计算)")
    gpa = Column(Float, nullable=True, comment="绩点(自动计算)")
    semester = Column(String(20), nullable=True, comment="学期")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), comment="创建时间")
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc),
                        onupdate=lambda: datetime.now(timezone.utc), comment="更新时间")

    # 关系
    student = relationship("Student", lazy="joined")
    course = relationship("Course", lazy="joined")

    def calculate_scores(self):
        """自动计算总成绩和绩点"""
        regular = self.regular_score or 0
        midterm = self.midterm_score or 0
        final = self.final_score or 0

        # 总成绩 = 平时*0.2 + 期中*0.3 + 期末*0.5
        self.total_score = round(regular * 0.2 + midterm * 0.3 + final * 0.5, 1)

        # GPA 计算: (总成绩 - 50) / 10, 不及格为0
        if self.total_score >= 60:
            self.gpa = round((self.total_score - 50) / 10, 1)
        else:
            self.gpa = 0.0

    def __repr__(self):
        return f"<Grade(student_id={self.student_id}, course_id={self.course_id}, total={self.total_score})>"
