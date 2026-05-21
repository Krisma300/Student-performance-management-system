"""认证服务"""

from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import verify_password, create_access_token, hash_password
from app.core.exceptions import UnauthorizedException, DuplicateException, BusinessException
from app.schemas.user import LoginRequest, LoginResponse, ChangePasswordRequest


class AuthService:
    """认证业务逻辑"""

    @staticmethod
    def login(db: Session, request: LoginRequest) -> LoginResponse:
        """用户登录"""
        user = db.query(User).filter(User.username == request.username).first()

        if user is None:
            raise UnauthorizedException("用户名或密码错误")

        if not verify_password(request.password, user.password_hash):
            raise UnauthorizedException("用户名或密码错误")

        if user.status != 1:
            raise UnauthorizedException("账号已被禁用，请联系管理员")

        # 创建 JWT 令牌
        token = create_access_token(data={"sub": str(user.id), "role": user.role})

        return LoginResponse(
            access_token=token,
            user_id=user.id,
            username=user.username,
            real_name=user.real_name,
            role=user.role,
            avatar=user.avatar,
        )

    @staticmethod
    def change_password(
        db: Session, user_id: int, request: ChangePasswordRequest
    ) -> bool:
        """修改密码"""
        user = db.query(User).filter(User.id == user_id).first()
        if user is None:
            raise BusinessException("用户不存在")

        if not verify_password(request.old_password, user.password_hash):
            raise BusinessException("旧密码错误")

        user.password_hash = hash_password(request.new_password)
        db.commit()
        return True

    @staticmethod
    def get_user_info(db: Session, user_id: int) -> User:
        """获取用户信息"""
        user = db.query(User).filter(User.id == user_id).first()
        if user is None:
            raise BusinessException("用户不存在")
        return user
