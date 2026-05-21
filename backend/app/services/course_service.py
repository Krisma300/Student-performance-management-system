"""课程服务"""

from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.course import Course
from app.models.teacher import Teacher
from app.schemas.course import CourseCreate, CourseUpdate
from app.core.exceptions import NotFoundException, DuplicateException
from app.utils.pagination import paginate


class CourseService:

    @staticmethod
    def get_list(db: Session, keyword: str = None,
                 page: int = 1, page_size: int = 10) -> tuple[list, dict]:
        query = db.query(Course)
        if keyword:
            query = query.filter(
                or_(Course.course_no.contains(keyword), Course.course_name.contains(keyword))
            )
        query = query.order_by(Course.id.desc())
        items, total = paginate(query, page, page_size)

        # 补充教师名称
        result = []
        for course in items:
            data = {
                "id": course.id,
                "course_no": course.course_no,
                "course_name": course.course_name,
                "credit": course.credit,
                "semester": course.semester,
                "teacher_id": course.teacher_id,
                "teacher_name": course.teacher.name if course.teacher else None,
                "description": course.description,
                "created_at": course.created_at,
            }
            result.append(data)
        return result, total

    @staticmethod
    def get_by_id(db: Session, course_id: int) -> Course:
        course = db.query(Course).filter(Course.id == course_id).first()
        if not course:
            raise NotFoundException("课程不存在")
        return course

    @staticmethod
    def create(db: Session, data: CourseCreate) -> Course:
        if db.query(Course).filter(Course.course_no == data.course_no).first():
            raise DuplicateException(f"课程编号 {data.course_no} 已存在")

        course = Course(
            course_no=data.course_no, course_name=data.course_name,
            credit=data.credit, semester=data.semester,
            teacher_id=data.teacher_id, description=data.description,
        )
        db.add(course)
        db.commit()
        db.refresh(course)
        return course

    @staticmethod
    def update(db: Session, course_id: int, data: CourseUpdate) -> Course:
        course = CourseService.get_by_id(db, course_id)
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(course, key, value)
        db.commit()
        db.refresh(course)
        return course

    @staticmethod
    def delete(db: Session, course_id: int) -> bool:
        course = CourseService.get_by_id(db, course_id)
        db.delete(course)
        db.commit()
        return True
