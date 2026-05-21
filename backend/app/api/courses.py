"""课程管理 API"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.course import CourseCreate, CourseUpdate, CourseOut
from app.services.course_service import CourseService
from app.utils.response import success, paginated

router = APIRouter(prefix="/courses", tags=["课程管理"])


@router.get("", summary="课程列表")
def get_courses(
    keyword: str = Query(None, description="搜索关键词"),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    items, total = CourseService.get_list(db, keyword, page, page_size)
    return paginated(items, total, page, page_size)


@router.get("/{course_id}", summary="课程详情")
def get_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    course = CourseService.get_by_id(db, course_id)
    data = {
        "id": course.id, "course_no": course.course_no, "course_name": course.course_name,
        "credit": course.credit, "semester": course.semester, "teacher_id": course.teacher_id,
        "teacher_name": course.teacher.name if course.teacher else None,
        "description": course.description, "created_at": course.created_at,
    }
    return success(data=data)


@router.post("", summary="新增课程")
def create_course(
    data: CourseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    course = CourseService.create(db, data)
    return success(data=CourseOut.model_validate(course).model_dump(), message="创建成功")


@router.put("/{course_id}", summary="编辑课程")
def update_course(
    course_id: int,
    data: CourseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    course = CourseService.update(db, course_id, data)
    return success(data=CourseOut.model_validate(course).model_dump(), message="更新成功")


@router.delete("/{course_id}", summary="删除课程")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    CourseService.delete(db, course_id)
    return success(message="删除成功")
