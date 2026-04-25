# 公共工具函数

def format_error_message(error: Exception) -> str:
    """格式化错误消息"""
    return str(error)


def validate_username(username: str) -> bool:
    """
    验证用户名有效性。
    
    规则：
    - 长度 3-50 字符
    - 只允许字母、数字、下划线
    """
    if not username or len(username) < 3 or len(username) > 50:
        return False
    return all(c.isalnum() or c == '_' for c in username)


def validate_email_format(email: str) -> bool:
    """简单的邮箱格式验证（Pydantic EmailStr 已处理）"""
    return "@" in email and "." in email.split("@")[1]
