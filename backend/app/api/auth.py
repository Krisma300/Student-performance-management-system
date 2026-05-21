"""认证 API"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import LoginRequest, ChangePasswordRequest, UserOut
from app.services.auth_service import AuthService
from app.core.dependencies import get_current_user
from app.models.user import User
from app.utils.response import success

router = APIRouter(prefix="/auth", tags=["认证管理"])


@router.post("/login", summary="用户登录")
def login(request: LoginRequest, db: Session = Depends(get_db)):
    """用户登录，返回 JWT 令牌"""
    result = AuthService.login(db, request)
    return success(data=result.model_dump(), message="登录成功")


@router.get("/info", summary="获取当前用户信息")
def get_user_info(current_user: User = Depends(get_current_user)):
    """获取当前登录用户信息"""
    return success(data=UserOut.model_validate(current_user).model_dump())


@router.post("/change-password", summary="修改密码")
def change_password(
    request: ChangePasswordRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """修改当前用户密码"""
    AuthService.change_password(db, current_user.id, request)
    return success(message="密码修改成功")


@router.post("/logout", summary="退出登录")
def logout(current_user: User = Depends(get_current_user)):
    """退出登录（前端清除 Token 即可）"""
    return success(message="退出成功")
