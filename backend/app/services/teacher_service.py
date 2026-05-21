"""教师服务"""

from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.teacher import Teacher
from app.models.user import User
from app.schemas.teacher import TeacherCreate, TeacherUpdate
from app.core.exceptions import NotFoundException, DuplicateException
from app.core.security import hash_password
from app.utils.pagination import paginate


class TeacherService:

    @staticmethod
    def get_list(db: Session, keyword: str = None,
                 page: int = 1, page_size: int = 10) -> tuple[list, int]:
        query = db.query(Teacher)
        if keyword:
            query = query.filter(
                or_(Teacher.teacher_no.contains(keyword), Teacher.name.contains(keyword))
            )
        query = query.order_by(Teacher.id.desc())
        return paginate(query, page, page_size)

    @staticmethod
    def get_by_id(db: Session, teacher_id: int) -> Teacher:
        teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
        if not teacher:
            raise NotFoundException("教师不存在")
        return teacher

    @staticmethod
    def create(db: Session, data: TeacherCreate) -> Teacher:
        if db.query(Teacher).filter(Teacher.teacher_no == data.teacher_no).first():
            raise DuplicateException(f"工号 {data.teacher_no} 已存在")

        user_id = None
        if data.username and data.password:
            if db.query(User).filter(User.username == data.username).first():
                raise DuplicateException(f"用户名 {data.username} 已存在")
            user = User(
                username=data.username,
                password_hash=hash_password(data.password),
                real_name=data.name,
                role="teacher",
                status=1,
            )
            db.add(user)
            db.flush()
            user_id = user.id

        teacher = Teacher(
            user_id=user_id, teacher_no=data.teacher_no, name=data.name,
            title=data.title, phone=data.phone, email=data.email, department=data.department,
        )
        db.add(teacher)
        db.commit()
        db.refresh(teacher)
        return teacher

    @staticmethod
    def update(db: Session, teacher_id: int, data: TeacherUpdate) -> Teacher:
        teacher = TeacherService.get_by_id(db, teacher_id)
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(teacher, key, value)
        db.commit()
        db.refresh(teacher)
        return teacher

    @staticmethod
    def delete(db: Session, teacher_id: int) -> bool:
        teacher = TeacherService.get_by_id(db, teacher_id)
        db.delete(teacher)
        db.commit()
        return True
