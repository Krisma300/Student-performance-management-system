"""成绩管理 API"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.grade import GradeCreate, GradeUpdate
from app.services.grade_service import GradeService
from app.utils.response import success, paginated

router = APIRouter(prefix="/grades", tags=["成绩管理"])


@router.get("", summary="成绩列表")
def get_grades(
    student_keyword: str = Query(None, description="学号/姓名"),
    course_id: int = Query(None, description="课程ID"),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    items, total = GradeService.get_list(db, student_keyword, course_id, page, page_size)
    return paginated(items, total, page, page_size)


@router.get("/{grade_id}", summary="成绩详情")
def get_grade(
    grade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    grade = GradeService.get_by_id(db, grade_id)
    return success(data={
        "id": grade.id, "student_id": grade.student_id, "course_id": grade.course_id,
        "student_no": grade.student.student_no if grade.student else None,
        "student_name": grade.student.name if grade.student else None,
        "course_no": grade.course.course_no if grade.course else None,
        "course_name": grade.course.course_name if grade.course else None,
        "regular_score": grade.regular_score, "midterm_score": grade.midterm_score,
        "final_score": grade.final_score, "total_score": grade.total_score,
        "gpa": grade.gpa, "semester": grade.semester, "created_at": grade.created_at,
    })


@router.post("", summary="录入成绩")
def create_grade(
    data: GradeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    grade = GradeService.create(db, data)
    return success(message="创建成功")


@router.put("/{grade_id}", summary="编辑成绩")
def update_grade(
    grade_id: int,
    data: GradeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    GradeService.update(db, grade_id, data)
    return success(message="更新成功")


@router.delete("/{grade_id}", summary="删除成绩")
def delete_grade(
    grade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    GradeService.delete(db, grade_id)
    return success(message="删除成功")
