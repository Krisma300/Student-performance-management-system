"""学生管理 API"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.student import StudentCreate, StudentUpdate, StudentOut
from app.services.student_service import StudentService
from app.utils.response import success, paginated

router = APIRouter(prefix="/students", tags=["学生管理"])


@router.get("", summary="学生列表")
def get_students(
    keyword: str = Query(None, description="搜索关键词(学号/姓名)"),
    class_id: int = Query(None, description="班级ID筛选"),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    items, total = StudentService.get_list(db, keyword, class_id, page, page_size)
    result = []
    for s in items:
        data = StudentOut.model_validate(s).model_dump()
        data["class_name"] = s.class_info.class_name if s.class_info else None
        result.append(data)
    return paginated(result, total, page, page_size)


@router.get("/{student_id}", summary="学生详情")
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    student = StudentService.get_by_id(db, student_id)
    data = StudentOut.model_validate(student).model_dump()
    data["class_name"] = student.class_info.class_name if student.class_info else None
    return success(data=data)


@router.post("", summary="新增学生")
def create_student(
    data: StudentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    student = StudentService.create(db, data)
    return success(data=StudentOut.model_validate(student).model_dump(), message="创建成功")


@router.put("/{student_id}", summary="编辑学生")
def update_student(
    student_id: int,
    data: StudentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    student = StudentService.update(db, student_id, data)
    return success(data=StudentOut.model_validate(student).model_dump(), message="更新成功")


@router.delete("/{student_id}", summary="删除学生")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    StudentService.delete(db, student_id)
    return success(message="删除成功")
