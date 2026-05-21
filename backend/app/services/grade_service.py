"""成绩服务"""

from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.grade import Grade
from app.models.student import Student
from app.models.course import Course
from app.schemas.grade import GradeCreate, GradeUpdate
from app.core.exceptions import NotFoundException, DuplicateException, BusinessException
from app.utils.pagination import paginate


class GradeService:

    @staticmethod
    def get_list(db: Session, student_keyword: str = None, course_id: int = None,
                 page: int = 1, page_size: int = 10) -> tuple[list, dict]:
        query = db.query(Grade)

        if student_keyword:
            query = query.join(Student).filter(
                or_(Student.student_no.contains(student_keyword),
                    Student.name.contains(student_keyword))
            )
        if course_id:
            query = query.filter(Grade.course_id == course_id)

        query = query.order_by(Grade.id.desc())
        items, total = paginate(query, page, page_size)

        result = []
        for grade in items:
            result.append({
                "id": grade.id,
                "student_id": grade.student_id,
                "course_id": grade.course_id,
                "student_no": grade.student.student_no if grade.student else None,
                "student_name": grade.student.name if grade.student else None,
                "course_no": grade.course.course_no if grade.course else None,
                "course_name": grade.course.course_name if grade.course else None,
                "regular_score": grade.regular_score,
                "midterm_score": grade.midterm_score,
                "final_score": grade.final_score,
                "total_score": grade.total_score,
                "gpa": grade.gpa,
                "semester": grade.semester,
                "created_at": grade.created_at,
            })
        return result, total

    @staticmethod
    def get_by_id(db: Session, grade_id: int) -> Grade:
        grade = db.query(Grade).filter(Grade.id == grade_id).first()
        if not grade:
            raise NotFoundException("成绩记录不存在")
        return grade

    @staticmethod
    def create(db: Session, data: GradeCreate) -> Grade:
        # 检查是否已存在该学生该课程的成绩
        existing = db.query(Grade).filter(
            Grade.student_id == data.student_id,
            Grade.course_id == data.course_id,
        ).first()
        if existing:
            raise DuplicateException("该学生该课程的成绩已存在，请直接编辑")

        grade = Grade(
            student_id=data.student_id, course_id=data.course_id,
            regular_score=data.regular_score, midterm_score=data.midterm_score,
            final_score=data.final_score, semester=data.semester,
        )
        grade.calculate_scores()
        db.add(grade)
        db.commit()
        db.refresh(grade)
        return grade

    @staticmethod
    def update(db: Session, grade_id: int, data: GradeUpdate) -> Grade:
        grade = GradeService.get_by_id(db, grade_id)
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(grade, key, value)
        grade.calculate_scores()
        db.commit()
        db.refresh(grade)
        return grade

    @staticmethod
    def delete(db: Session, grade_id: int) -> bool:
        grade = GradeService.get_by_id(db, grade_id)
        db.delete(grade)
        db.commit()
        return True
