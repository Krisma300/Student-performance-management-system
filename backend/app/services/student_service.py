"""学生服务"""

from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.student import Student
from app.models.class_info import ClassInfo
from app.models.user import User
from app.schemas.student import StudentCreate, StudentUpdate
from app.core.exceptions import NotFoundException, DuplicateException
from app.core.security import hash_password
from app.utils.pagination import paginate


class StudentService:

    @staticmethod
    def get_list(db: Session, keyword: str = None, class_id: int = None,
                 page: int = 1, page_size: int = 10) -> tuple[list, int]:
        """分页查询学生"""
        query = db.query(Student)

        if keyword:
            query = query.filter(
                or_(Student.student_no.contains(keyword), Student.name.contains(keyword))
            )
        if class_id:
            query = query.filter(Student.class_id == class_id)

        query = query.order_by(Student.id.desc())
        return paginate(query, page, page_size)

    @staticmethod
    def get_by_id(db: Session, student_id: int) -> Student:
        """获取学生详情"""
        student = db.query(Student).filter(Student.id == student_id).first()
        if not student:
            raise NotFoundException("学生不存在")
        return student

    @staticmethod
    def create(db: Session, data: StudentCreate) -> Student:
        """创建学生"""
        # 检查学号唯一
        if db.query(Student).filter(Student.student_no == data.student_no).first():
            raise DuplicateException(f"学号 {data.student_no} 已存在")

        # 如果提供了用户名密码，创建关联用户账号
        user_id = None
        if data.username and data.password:
            if db.query(User).filter(User.username == data.username).first():
                raise DuplicateException(f"用户名 {data.username} 已存在")
            user = User(
                username=data.username,
                password_hash=hash_password(data.password),
                real_name=data.name,
                role="student",
                status=1,
            )
            db.add(user)
            db.flush()
            user_id = user.id

        student = Student(
            user_id=user_id,
            student_no=data.student_no,
            name=data.name,
            gender=data.gender,
            age=data.age,
            phone=data.phone,
            email=data.email,
            class_id=data.class_id,
            enrollment_date=data.enrollment_date,
        )
        db.add(student)
        db.commit()
        db.refresh(student)
        return student

    @staticmethod
    def update(db: Session, student_id: int, data: StudentUpdate) -> Student:
        """更新学生"""
        student = StudentService.get_by_id(db, student_id)
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(student, key, value)
        db.commit()
        db.refresh(student)
        return student

    @staticmethod
    def delete(db: Session, student_id: int) -> bool:
        """删除学生"""
        student = StudentService.get_by_id(db, student_id)
        db.delete(student)
        db.commit()
        return True
