"""统计分析 API"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.services.statistics_service import StatisticsService
from app.utils.response import success

router = APIRouter(prefix="/statistics", tags=["统计分析"])


@router.get("/dashboard", summary="首页统计")
def get_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = StatisticsService.get_dashboard(db)
    return success(data=data)


@router.get("/course-avg", summary="各课程平均分")
def get_course_avg_scores(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = StatisticsService.get_course_avg_scores(db)
    return success(data=data)


@router.get("/score-distribution", summary="成绩分布")
def get_score_distribution(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = StatisticsService.get_score_distribution(db)
    return success(data=data)


@router.get("/student-ranking", summary="学生排名")
def get_student_ranking(
    course_id: int = Query(None, description="课程ID筛选"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = StatisticsService.get_student_ranking(db, course_id)
    return success(data=data)
