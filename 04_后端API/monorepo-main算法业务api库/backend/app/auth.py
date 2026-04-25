from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import JWTError, jwt
from fastapi import HTTPException, status
from app.config import settings


# ============ 密码加密和验证 ============

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
    bcrypt__rounds=12  # bcrypt round count (防暴力破解)
)


def hash_password(password: str) -> str:
    """
    使用 bcrypt 加密密码。
    
    Args:
        password: 明文密码
        
    Returns:
        bcrypt hash 值（包含 salt 和 round count）
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证密码是否匹配。
    
    Args:
        plain_password: 用户输入的明文密码
        hashed_password: 数据库存储的 bcrypt hash
        
    Returns:
        bool: True 表示密码正确，False 表示密码错误
    """
    return pwd_context.verify(plain_password, hashed_password)


# ============ JWT 生成和校验 ============

def create_access_token(
    data: dict,
    expires_delta: Optional[timedelta] = None
) -> str:
    """
    生成 JWT access token。
    
    Args:
        data: token 中包含的数据，建议包含 user_id、username 等
        expires_delta: token 有效期，如果为 None 则使用配置文件中的 JWT_EXPIRE_MINUTES
        
    Returns:
        JWT token 字符串
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.JWT_EXPIRE_MINUTES
        )
    
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )
    return encoded_jwt


def decode_access_token(token: str) -> dict:
    """
    解析和校验 JWT token。
    
    Args:
        token: JWT token 字符串
        
    Returns:
        token 中的数据字典
        
    Raises:
        HTTPException: token 无效或过期时抛出
    """
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )
        return payload
    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的 token",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def get_current_user(token: str) -> dict:
    """
    从 Authorization header 中提取并校验 token（依赖注入）。
    
    使用方式：
        @router.get("/me")
        async def get_me(current_user: dict = Depends(get_current_user)):
            return current_user
    
    Args:
        token: 来自 Authorization: Bearer <token> header
        
    Returns:
        token 中的用户信息
        
    Raises:
        HTTPException: 401 Unauthorized
    """
    # 注意：FastAPI 会自动从 Authorization header 中提取 Bearer token
    # 在实际路由中，应该使用 HTTPBearer 或手动处理 header
    
    payload = decode_access_token(token)
    user_id: int = payload.get("user_id")
    username: str = payload.get("username")
    
    if user_id is None or username is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的 token 数据",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return {"user_id": user_id, "username": username}
