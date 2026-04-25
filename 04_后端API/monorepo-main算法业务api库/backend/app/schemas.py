from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


# ============ 注册相关 ============

class RegisterRequest(BaseModel):
    """用户注册请求"""
    username: str = Field(..., min_length=3, max_length=50, description="用户名，3-50字符")
    email: EmailStr = Field(..., description="邮箱地址")
    password: str = Field(..., min_length=8, description="密码，至少8个字符")
    password_confirm: str = Field(..., description="确认密码")

    class Config:
        json_schema_extra = {
            "example": {
                "username": "john_doe",
                "email": "john@example.com",
                "password": "SecurePass123",
                "password_confirm": "SecurePass123"
            }
        }


class RegisterResponse(BaseModel):
    """用户注册响应"""
    message: str = Field(..., description="提示消息")

    class Config:
        json_schema_extra = {
            "example": {
                "message": "请查收邮件中的验证码"
            }
        }


# ============ 邮箱验证相关 ============

class EmailVerifyRequest(BaseModel):
    """邮箱验证请求"""
    email: EmailStr = Field(..., description="邮箱地址")
    code: str = Field(..., min_length=6, max_length=6, description="6位验证码")

    class Config:
        json_schema_extra = {
            "example": {
                "email": "john@example.com",
                "code": "123456"
            }
        }


class EmailVerifyResponse(BaseModel):
    """邮箱验证响应"""
    message: str = Field(..., description="提示消息")

    class Config:
        json_schema_extra = {
            "example": {
                "message": "邮箱验证成功"
            }
        }


# ============ 登录相关 ============

class LoginRequest(BaseModel):
    """用户登录请求"""
    username: str = Field(..., description="用户名")
    password: str = Field(..., description="密码")

    class Config:
        json_schema_extra = {
            "example": {
                "username": "john_doe",
                "password": "SecurePass123"
            }
        }


class LoginResponse(BaseModel):
    """用户登录响应"""
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token类型")

    class Config:
        json_schema_extra = {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer"
            }
        }


# ============ 当前用户相关 ============

class UserResponse(BaseModel):
    """用户信息响应"""
    id: int = Field(..., description="用户ID")
    username: str = Field(..., description="用户名")
    email: str = Field(..., description="邮箱")
    is_verified: bool = Field(..., description="邮箱是否验证")
    created_at: datetime = Field(..., description="创建时间")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "username": "john_doe",
                "email": "john@example.com",
                "is_verified": True,
                "created_at": "2026-03-14T12:00:00"
            }
        }


# ============ Token 相关 ============

class TokenData(BaseModel):
    """JWT Token 数据"""
    user_id: int
    username: str
    exp: int  # exp epoch timestamp
