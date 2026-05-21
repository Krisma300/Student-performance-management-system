"""教师管理 API"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.teacher import TeacherCreate, TeacherUpdate, TeacherOut
from app.services.teacher_service import TeacherService
from app.utils.response import success, paginated

router = APIRouter(prefix="/teachers", tags=["教师管理"])


@router.get("", summary="教师列表")
def get_teachers(
    keyword: str = Query(None, description="搜索关键词(工号/姓名)"),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    items, total = TeacherService.get_list(db, keyword, page, page_size)
    result = [TeacherOut.model_validate(t).model_dump() for t in items]
    return paginated(result, total, page, page_size)


@router.get("/{teacher_id}", summary="教师详情")
def get_teacher(
    teacher_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    teacher = TeacherService.get_by_id(db, teacher_id)
    return success(data=TeacherOut.model_validate(teacher).model_dump())


@router.post("", summary="新增教师")
def create_teacher(
    data: TeacherCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    teacher = TeacherService.create(db, data)
    return success(data=TeacherOut.model_validate(teacher).model_dump(), message="创建成功")


@router.put("/{teacher_id}", summary="编辑教师")
def update_teacher(
    teacher_id: int,
    data: TeacherUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    teacher = TeacherService.update(db, teacher_id, data)
    return success(data=TeacherOut.model_validate(teacher).model_dump(), message="更新成功")


@router.delete("/{teacher_id}", summary="删除教师")
def delete_teacher(
    teacher_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    TeacherService.delete(db, teacher_id)
    return success(message="删除成功")
