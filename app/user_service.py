"""
用户服务模块 - 提供用户管理的业务逻辑
"""
from typing import List, Optional
from app.models import User


class UserServiceError(Exception):
    """用户服务自定义异常"""
    pass


class UserService:
    """用户管理服务类"""

    def __init__(self):
        self._users: dict[str, User] = {}  # username -> User

    @property
    def user_count(self) -> int:
        """获取用户总数"""
        return len(self._users)

    def register(self, username: str, email: str, age: int = None) -> User:
        """
        注册新用户
        :param username: 用户名
        :param email: 邮箱
        :param age: 年龄（可选）
        :return: 创建的用户对象
        :raises UserServiceError: 参数验证失败或用户名已存在
        """
        # 验证用户名
        if not User.validate_username(username):
            raise UserServiceError(
                f"无效的用户名 '{username}'：需要3-20个字符，只能包含字母、数字和下划线"
            )

        # 验证邮箱
        if not User.validate_email(email):
            raise UserServiceError(f"无效的邮箱地址 '{email}'")

        # 验证年龄（如果提供）
        if age is not None and not User.validate_age(age):
            raise UserServiceError(f"无效的年龄 '{age}'：需要0-150之间的整数")

        # 检查用户名是否已存在
        if username in self._users:
            raise UserServiceError(f"用户名 '{username}' 已被注册")

        # 检查邮箱是否已被使用
        for user in self._users.values():
            if user.email == email:
                raise UserServiceError(f"邮箱 '{email}' 已被使用")

        # 创建用户
        user = User(username=username, email=email, age=age)
        self._users[username] = user
        return user

    def get_user(self, username: str) -> Optional[User]:
        """
        根据用户名获取用户
        :param username: 用户名
        :return: 用户对象，不存在返回None
        """
        return self._users.get(username)

    def get_all_users(self) -> List[User]:
        """获取所有用户列表"""
        return list(self._users.values())

    def update_email(self, username: str, new_email: str) -> User:
        """
        更新用户邮箱
        :param username: 用户名
        :param new_email: 新邮箱
        :return: 更新后的用户对象
        :raises UserServiceError: 用户不存在或邮箱格式无效
        """
        user = self._users.get(username)
        if not user:
            raise UserServiceError(f"用户 '{username}' 不存在")

        if not User.validate_email(new_email):
            raise UserServiceError(f"无效的邮箱地址 '{new_email}'")

        # 检查新邮箱是否已被其他用户使用
        for existing_user in self._users.values():
            if existing_user.username != username and existing_user.email == new_email:
                raise UserServiceError(f"邮箱 '{new_email}' 已被其他用户使用")

        user.email = new_email
        return user

    def deactivate_user(self, username: str) -> User:
        """
        停用用户
        :param username: 用户名
        :return: 更新后的用户对象
        :raises UserServiceError: 用户不存在
        """
        user = self._users.get(username)
        if not user:
            raise UserServiceError(f"用户 '{username}' 不存在")

        if not user.is_active:
            raise UserServiceError(f"用户 '{username}' 已经是停用状态")

        user.is_active = False
        return user

    def activate_user(self, username: str) -> User:
        """
        激活用户
        :param username: 用户名
        :return: 更新后的用户对象
        :raises UserServiceError: 用户不存在
        """
        user = self._users.get(username)
        if not user:
            raise UserServiceError(f"用户 '{username}' 不存在")

        if user.is_active:
            raise UserServiceError(f"用户 '{username}' 已经是激活状态")

        user.is_active = True
        return user

    def delete_user(self, username: str) -> bool:
        """
        删除用户
        :param username: 用户名
        :return: 是否删除成功
        :raises UserServiceError: 用户不存在
        """
        if username not in self._users:
            raise UserServiceError(f"用户 '{username}' 不存在")

        del self._users[username]
        return True

    def search_users(self, keyword: str) -> List[User]:
        """
        搜索用户（按用户名或邮箱模糊匹配）
        :param keyword: 搜索关键词
        :return: 匹配的用户列表
        """
        keyword_lower = keyword.lower()
        results = []
        for user in self._users.values():
            if keyword_lower in user.username.lower() or keyword_lower in user.email.lower():
                results.append(user)
        return results

    def get_active_users(self) -> List[User]:
        """获取所有激活状态的用户"""
        return [user for user in self._users.values() if user.is_active]

    def get_inactive_users(self) -> List[User]:
        """获取所有停用状态的用户"""
        return [user for user in self._users.values() if not user.is_active]
