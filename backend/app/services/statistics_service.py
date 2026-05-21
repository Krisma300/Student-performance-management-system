"""统计分析服务"""

from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.student import Student
from app.models.teacher import Teacher
from app.models.course import Course
from app.models.grade import Grade


class StatisticsService:

    @staticmethod
    def get_dashboard(db: Session) -> dict:
        """首页统计数据"""
        student_count = db.query(func.count(Student.id)).scalar() or 0
        teacher_count = db.query(func.count(Teacher.id)).scalar() or 0
        course_count = db.query(func.count(Course.id)).scalar() or 0
        grade_count = db.query(func.count(Grade.id)).scalar() or 0

        return {
            "student_count": student_count,
            "teacher_count": teacher_count,
            "course_count": course_count,
            "grade_count": grade_count,
        }

    @staticmethod
    def get_course_avg_scores(db: Session) -> list:
        """各课程平均分"""
        results = db.query(
            Course.course_name,
            func.avg(Grade.total_score).label("avg_score"),
            func.count(Grade.id).label("count"),
        ).join(Grade, Grade.course_id == Course.id).group_by(Course.id).all()

        return [
            {"course_name": r.course_name, "avg_score": round(float(r.avg_score), 1), "count": r.count}
            for r in results
        ]

    @staticmethod
    def get_score_distribution(db: Session) -> list:
        """成绩分布（优秀/良好/中等/及格/不及格）"""
        results = db.query(
            func.count(Grade.id).filter(Grade.total_score >= 90).label("excellent"),
            func.count(Grade.id).filter(Grade.total_score >= 80, Grade.total_score < 90).label("good"),
            func.count(Grade.id).filter(Grade.total_score >= 70, Grade.total_score < 80).label("medium"),
            func.count(Grade.id).filter(Grade.total_score >= 60, Grade.total_score < 70).label("pass"),
            func.count(Grade.id).filter(Grade.total_score < 60).label("fail"),
        ).first()

        return [
            {"value": int(results.excellent), "name": "优秀(90-100)"},
            {"value": int(results.good), "name": "良好(80-89)"},
            {"value": int(results.medium), "name": "中等(70-79)"},
            {"value": int(results.pass_), "name": "及格(60-69)"},
            {"value": int(results.fail), "name": "不及格(<60)"},
        ]

    @staticmethod
    def get_student_ranking(db: Session, course_id: int = None) -> list:
        """学生排名"""
        query = db.query(
            Student.name,
            func.avg(Grade.total_score).label("avg_score"),
        ).join(Grade, Grade.student_id == Student.id)

        if course_id:
            query = query.filter(Grade.course_id == course_id)

        results = query.group_by(Student.id).order_by(
            func.avg(Grade.total_score).desc()
        ).limit(10).all()

        return [
            {"student_name": r.name, "avg_score": round(float(r.avg_score), 1)}
            for r in results
        ]
