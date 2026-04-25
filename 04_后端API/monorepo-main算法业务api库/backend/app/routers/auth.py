from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas import (
    RegisterRequest, RegisterResponse,
    EmailVerifyRequest, EmailVerifyResponse,
    LoginRequest, LoginResponse,
    UserResponse
)
from app.services.auth import (
    register_user, verify_email, login_user, get_user_by_id
)
from app.database import get_db
from app.auth import decode_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
    responses={401: {"description": "Unauthorized"}}
)

security = HTTPBearer()


# ============ 用户注册 ============

@router.post(
    "/register",
    response_model=RegisterResponse,
    summary="用户注册",
    status_code=status.HTTP_200_OK,
    responses={
        400: {"description": "用户已存在或密码不一致"},
        422: {"description": "请求数据格式错误"}
    }
)
async def register(
    request: RegisterRequest,
    db: AsyncSession = Depends(get_db)
) -> RegisterResponse:
    """
    用户注册接口。
    
    **请求体**：
    - **username**: 用户名（3-50字符）
    - **email**: 邮箱地址
    - **password**: 密码（至少8个字符）
    - **password_confirm**: 确认密码
    
    **返回**：
    - **message**: 提示消息，"请查收邮件中的验证码"
    
    **异常**：
    - **400**: 用户名或邮箱已存在、两次密码不一致
    - **500**: 邮件发送失败
    
    **流程**：
    1. 检查用户名/邮箱重复
    2. 验证密码一致性
    3. 创建用户（邮箱标记为未验证）
    4. 生成 6 位验证码
    5. 发送验证邮件
    """
    result = await register_user(request, db)
    return RegisterResponse(**result)


# ============ 邮箱验证 ============

@router.post(
    "/verify-email",
    response_model=EmailVerifyResponse,
    summary="验证邮箱",
    status_code=status.HTTP_200_OK,
    responses={
        400: {"description": "验证码错误或过期"},
        404: {"description": "用户不存在"}
    }
)
async def verify_email_endpoint(
    request: EmailVerifyRequest,
    db: AsyncSession = Depends(get_db)
) -> EmailVerifyResponse:
    """
    邮箱验证接口。
    
    **请求体**：
    - **email**: 邮箱地址
    - **code**: 6位验证码（从邮件获取）
    
    **返回**：
    - **message**: 提示消息，"邮箱验证成功"
    
    **异常**：
    - **400**: 验证码错误或已过期
    - **404**: 用户不存在
    
    **流程**：
    1. 从 Redis 获取存储的验证码
    2. 对比用户输入的验证码
    3. 验证成功则标记用户邮箱为已验证
    4. 删除已使用的验证码
    """
    result = await verify_email(request.email, request.code, db)
    return EmailVerifyResponse(**result)


# ============ 用户登录 ============

@router.post(
    "/login",
    response_model=LoginResponse,
    summary="用户登录",
    status_code=status.HTTP_200_OK,
    responses={
        401: {"description": "用户名或密码错误"},
        403: {"description": "邮箱未验证"}
    }
)
async def login(
    request: LoginRequest,
    db: AsyncSession = Depends(get_db)
) -> LoginResponse:
    """
    用户登录接口。
    
    **请求体**：
    - **username**: 用户名
    - **password**: 密码
    
    **返回**：
    - **access_token**: JWT Token（30分钟有效期）
    - **token_type**: "bearer"
    
    **异常**：
    - **401**: 用户名或密码错误
    - **403**: 邮箱未验证
    
    **流程**：
    1. 查询用户
    2. 检查邮箱是否已验证
    3. 验证密码
    4. 生成 JWT Token
    
    **使用 Token**：
    在后续请求的 `Authorization` header 中填入：
    ```
    Authorization: Bearer <access_token>
    ```
    """
    result = await login_user(request, db)
    return LoginResponse(**result)


# ============ 获取当前用户信息 ============

@router.get(
    "/me",
    response_model=UserResponse,
    summary="获取当前用户信息",
    status_code=status.HTTP_200_OK,
    responses={
        401: {"description": "Token 无效或过期"}
    }
)
async def get_current_user_info(
    credentials: HTTPAuthCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
) -> UserResponse:
    """
    获取当前登录用户的信息。
    
    **请求头**：
    ```
    Authorization: Bearer <access_token>
    ```
    
    **返回**：
    - **id**: 用户 ID
    - **username**: 用户名
    - **email**: 邮箱
    - **is_verified**: 邮箱是否验证
    - **created_at**: 创建时间
    
    **异常**：
    - **401**: Token 无效或过期
    
    **流程**：
    1. 解析 Bearer Token
    2. 从 Token 中提取 user_id
    3. 查询数据库获取用户信息
    4. 返回用户数据
    """
    
    # 解析 token
    try:
        payload = decode_access_token(credentials.credentials)
        user_id: int = payload.get("user_id")
        
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="无效的 token"
            )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的 token"
        )
    
    # 查询用户
    user = await get_user_by_id(user_id, db)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用户不存在"
        )
    
    return UserResponse.model_validate(user)
