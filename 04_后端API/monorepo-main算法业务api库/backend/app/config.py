import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置"""
    
    # ============ 数据库配置 ============
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "mysql+aiomysql://root:password@localhost:3306/myproject"
    )
    
    # ============ JWT 配置 ============
    JWT_SECRET_KEY: str = os.getenv(
        "JWT_SECRET_KEY",
        "your-secret-key-change-me-in-production"
    )
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 30
    
    # ============ Redis 配置 ============
    REDIS_URL: str = os.getenv(
        "REDIS_URL",
        "redis://localhost:6379"
    )
    
    # ============ 邮件配置（SMTP）============
    SMTP_SERVER: str = os.getenv(
        "SMTP_SERVER",
        "smtp.qq.com"
    )
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER: str = os.getenv(
        "SMTP_USER",
        "your-email@qq.com"
    )
    SMTP_PASSWORD: str = os.getenv(
        "SMTP_PASSWORD",
        "your-app-password"
    )
    EMAIL_FROM: str = os.getenv(
        "EMAIL_FROM",
        "noreply@intellicoretech.cn"
    )
    
    # ============ 验证码配置 ============
    VERIFICATION_CODE_LENGTH: int = 6
    VERIFICATION_CODE_EXPIRE_MINUTES: int = 5
    
    # ============ 应用配置 ============
    APP_TITLE: str = "IntelliCore Tech API"
    APP_VERSION: str = "v1.0"
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# 全局单例
settings = Settings()
