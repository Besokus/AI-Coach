import random
import string
import aioredis
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from datetime import datetime, timedelta
import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from app.models import User, EmailVerificationCode
from app.schemas import RegisterRequest, LoginRequest
from app.auth import hash_password, verify_password, create_access_token
from app.config import settings


# ============ Redis 连接 ============

async def get_redis():
    """获取 Redis 连接"""
    redis = await aioredis.from_url(settings.REDIS_URL)
    return redis


async def close_redis(redis):
    """关闭 Redis 连接"""
    await redis.close()


# ============ 邮件发送 ============

async def send_verification_email(email: str, code: str) -> bool:
    """
    发送邮箱验证码。
    
    Args:
        email: 目标邮箱
        code: 6位验证码
        
    Returns:
        bool: 成功返回 True，失败返回 False
    """
    try:
        # 邮件内容
        subject = "IntelliCore Tech - 邮箱验证码"
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6;">
                <h2>邮箱验证</h2>
                <p>您好，感谢注册 IntelliCore Tech！</p>
                <p>请输入以下验证码以完成邮箱验证：</p>
                <div style="background-color: #f0f0f0; padding: 20px; border-radius: 5px; margin: 20px 0;">
                    <h1 style="color: #333; text-align: center; letter-spacing: 5px;">{code}</h1>
                </div>
                <p>验证码有效期为 {settings.VERIFICATION_CODE_EXPIRE_MINUTES} 分钟。</p>
                <p>如果您没有进行此操作，请忽略此邮件。</p>
                <hr>
                <p style="color: #999; font-size: 12px;">此邮件由系统自动发送，请勿回复。</p>
            </body>
        </html>
        """
        
        # 创建邮件
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = settings.EMAIL_FROM
        msg["To"] = email
        
        msg.attach(MIMEText(html_content, "html"))
        
        # 发送邮件
        async with aiosmtplib.SMTP(hostname=settings.SMTP_SERVER, port=settings.SMTP_PORT) as smtp:
            await smtp.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            await smtp.send_message(msg)
        
        return True
    except Exception as e:
        print(f"Failed to send verification email to {email}: {e}")
        return False


# ============ 验证码管理 ============

async def generate_verification_code() -> str:
    """生成随机 6 位数字验证码"""
    return ''.join(random.choices(string.digits, k=settings.VERIFICATION_CODE_LENGTH))


async def save_verification_code(email: str, code: str, redis: aioredis.Redis) -> bool:
    """
    将验证码保存到 Redis（5分钟有效期）。
    
    Args:
        email: 邮箱
        code: 验证码
        redis: Redis 连接
        
    Returns:
        bool: 成功返回 True
    """
    key = f"verify:{email}"
    ttl = settings.VERIFICATION_CODE_EXPIRE_MINUTES * 60  # 转换为秒
    await redis.setex(key, ttl, code)
    return True


async def get_verification_code(email: str, redis: aioredis.Redis) -> str | None:
    """
    从 Redis 获取验证码。
    
    Args:
        email: 邮箱
        redis: Redis 连接
        
    Returns:
        str: 验证码（如果存在），None: 不存在或已过期
    """
    key = f"verify:{email}"
    code = await redis.get(key)
    return code.decode() if code else None


async def delete_verification_code(email: str, redis: aioredis.Redis) -> None:
    """删除已使用的验证码"""
    key = f"verify:{email}"
    await redis.delete(key)


# ============ 用户管理 ============

async def register_user(
    request: RegisterRequest,
    db: AsyncSession
) -> dict:
    """
    用户注册流程。
    
    1. 检查用户名/邮箱是否已存在
    2. 密码一致性检查
    3. 创建用户（is_verified=False）
    4. 生成验证码
    5. 保存验证码到 Redis
    6. 发送验证邮件
    
    Args:
        request: 注册请求数据
        db: 数据库 session
        
    Returns:
        dict: {"message": "..."}
        
    Raises:
        HTTPException: 用户已存在、密码不一致等
    """
    
    # 检查密码一致性
    if request.password != request.password_confirm:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="两次输入的密码不一致"
        )
    
    # 检查用户名是否已存在
    stmt = select(User).where(User.username == request.username)
    result = await db.execute(stmt)
    if result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名已存在"
        )
    
    # 检查邮箱是否已存在
    stmt = select(User).where(User.email == request.email)
    result = await db.execute(stmt)
    if result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="邮箱已被注册"
        )
    
    # 创建新用户
    hashed_password = hash_password(request.password)
    new_user = User(
        username=request.username,
        email=request.email,
        password_hash=hashed_password,
        is_verified=False
    )
    
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    
    # 生成验证码并发送邮件
    try:
        redis = await get_redis()
        code = await generate_verification_code()
        await save_verification_code(request.email, code, redis)
        
        # 异步发送邮件（不阻塞响应）
        await send_verification_email(request.email, code)
        
        await close_redis(redis)
        
        return {
            "message": "注册成功，请查收邮件中的验证码"
        }
    except Exception as e:
        print(f"Failed to send verification email: {e}")
        # 即使邮件发送失败，用户仍然已注册，只是无法验证
        # 后续可以选择回滚或重试
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="邮件发送失败，请稍后重试"
        )


async def verify_email(
    email: str,
    code: str,
    db: AsyncSession
) -> dict:
    """
    验证邮箱。
    
    1. 从 Redis 中获取存储的验证码
    2. 对比用户输入的验证码
    3. 如果正确，标记用户 is_verified=True
    4. 删除 Redis 中的验证码
    
    Args:
        email: 用户邮箱
        code: 用户输入的验证码
        db: 数据库 session
        
    Returns:
        dict: {"message": "..."}
        
    Raises:
        HTTPException: 验证码错误或过期、用户不存在
    """
    
    # 从 Redis 获取验证码
    redis = await get_redis()
    stored_code = await get_verification_code(email, redis)
    
    if not stored_code:
        await close_redis(redis)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="验证码已过期或不存在，请重新注册"
        )
    
    # 对比验证码
    if code != stored_code:
        await close_redis(redis)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="验证码错误"
        )
    
    # 查询用户
    stmt = select(User).where(User.email == email)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if not user:
        await close_redis(redis)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用户不存在"
        )
    
    # 标记用户为已验证
    user.is_verified = True
    user.updated_at = datetime.utcnow()
    db.add(user)
    await db.commit()
    
    # 删除已使用的验证码
    await delete_verification_code(email, redis)
    await close_redis(redis)
    
    return {
        "message": "邮箱验证成功"
    }


async def login_user(
    request: LoginRequest,
    db: AsyncSession
) -> dict:
    """
    用户登录流程。
    
    1. 查询用户
    2. 检查用户是否已验证邮箱
    3. 验证密码
    4. 生成 JWT token
    
    Args:
        request: 登录请求数据
        db: 数据库 session
        
    Returns:
        dict: {"access_token": "...", "token_type": "bearer"}
        
    Raises:
        HTTPException: 用户不存在、密码错误、邮箱未验证等
    """
    
    # 查询用户
    stmt = select(User).where(User.username == request.username)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误"
        )
    
    # 检查邮箱是否验证
    if not user.is_verified:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="请先验证邮箱，无法登录"
        )
    
    # 验证密码
    if not verify_password(request.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误"
        )
    
    # 生成 JWT token
    access_token = create_access_token(
        data={
            "user_id": user.id,
            "username": user.username
        }
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


async def get_user_by_id(
    user_id: int,
    db: AsyncSession
) -> User | None:
    """
    根据用户 ID 查询用户。
    
    Args:
        user_id: 用户 ID
        db: 数据库 session
        
    Returns:
        User: 用户对象，如果不存在返回 None
    """
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()
