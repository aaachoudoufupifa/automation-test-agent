"""
用户模型模块 - 定义用户相关的数据模型
"""
import re
from datetime import datetime


class User:
    """用户模型类"""

    def __init__(self, username: str, email: str, age: int = None):
        self.username = username
        self.email = email
        self.age = age
        self.created_at = datetime.now()
        self.is_active = True

    def __repr__(self):
        return f"User(username='{self.username}', email='{self.email}')"

    def __eq__(self, other):
        if not isinstance(other, User):
            return False
        return self.username == other.username and self.email == other.email

    def to_dict(self) -> dict:
        """将用户对象转换为字典"""
        return {
            "username": self.username,
            "email": self.email,
            "age": self.age,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat(),
        }

    @staticmethod
    def validate_email(email: str) -> bool:
        """验证邮箱格式"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))

    @staticmethod
    def validate_username(username: str) -> bool:
        """验证用户名：3-20个字符，只能包含字母、数字和下划线"""
        pattern = r'^[a-zA-Z0-9_]{3,20}$'
        return bool(re.match(pattern, username))

    @staticmethod
    def validate_age(age) -> bool:
        """验证年龄：必须是整数且在0-150之间"""
        if not isinstance(age, int) or isinstance(age, bool):
            return False
        return 0 <= age <= 150
