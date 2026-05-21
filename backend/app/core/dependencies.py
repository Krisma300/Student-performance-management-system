"""权限依赖注入"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.database import get_db
from app.core.security import decode_access_token
from app.models.user import User
from app.core.exceptions import UnauthorizedException, ForbiddenException

security_scheme = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    db: Session = Depends(get_db),
) -> User:
    """获取当前登录用户"""
    token = credentials.credentials
    payload = decode_access_token(token)
    if payload is None:
        raise UnauthorizedException("无效的访问令牌")

    user_id = payload.get("sub")
    if user_id is None:
        raise UnauthorizedException("令牌格式错误")

    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise UnauthorizedException("用户不存在")

    if user.status != 1:
        raise UnauthorizedException("账号已被禁用")

    return user


def require_role(*allowed_roles: str):
    """角色权限检查"""

    def role_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in allowed_roles:
            raise ForbiddenException(f"需要角色: {', '.join(allowed_roles)}")
        return current_user

    return role_checker


def require_admin(current_user: User = Depends(get_current_user)) -> User:
    """要求管理员权限"""
    if current_user.role != "admin":
        raise ForbiddenException("需要管理员权限")
    return current_user
