"""数据模型集合"""

from app.models.user import User
from app.models.class_info import ClassInfo
from app.models.student import Student
from app.models.teacher import Teacher
from app.models.course import Course
from app.models.grade import Grade
from app.models.enrollment import Enrollment

__all__ = [
    "User",
    "ClassInfo",
    "Student",
    "Teacher",
    "Course",
    "Grade",
    "Enrollment",
]
