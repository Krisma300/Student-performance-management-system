"""全局异常处理"""

from fastapi import HTTPException, status


class BusinessException(HTTPException):
    """业务异常基类"""

    def __init__(self, detail: str, status_code: int = 400):
        super().__init__(status_code=status_code, detail=detail)


class NotFoundException(BusinessException):
    """资源不存在"""

    def __init__(self, detail: str = "资源不存在"):
        super().__init__(detail=detail, status_code=status.HTTP_404_NOT_FOUND)


class UnauthorizedException(BusinessException):
    """未认证"""

    def __init__(self, detail: str = "未登录或令牌已过期"):
        super().__init__(detail=detail, status_code=status.HTTP_401_UNAUTHORIZED)


class ForbiddenException(BusinessException):
    """无权限"""

    def __init__(self, detail: str = "没有操作权限"):
        super().__init__(detail=detail, status_code=status.HTTP_403_FORBIDDEN)


class DuplicateException(BusinessException):
    """数据重复"""

    def __init__(self, detail: str = "数据已存在"):
        super().__init__(detail=detail, status_code=status.HTTP_409_CONFLICT)
