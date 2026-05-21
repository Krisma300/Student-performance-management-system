"""应用配置管理"""

from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    """全局配置"""

    # 应用信息
    APP_NAME: str = "学生成绩管理系统"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "基于 FastAPI + Vue3 的学生成绩管理系统"

    # 数据库
    DATABASE_URL: str = f"sqlite:///{Path(__file__).parent.parent / 'data' / 'grade_system.db'}"

    # JWT 配置
    SECRET_KEY: str = "your-secret-key-change-in-production-2024-grade-system"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24小时

    # 分页默认值
    DEFAULT_PAGE_SIZE: int = 10
    MAX_PAGE_SIZE: int = 100

    # 文件上传
    UPLOAD_DIR: str = str(Path(__file__).parent.parent / "uploads")
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB

    # CORS
    CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]

    class Config:
        env_file = str(Path(__file__).parent.parent / ".env")
        env_file_encoding = "utf-8"


settings = Settings()
