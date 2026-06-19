"""
pytest 共享 fixtures 配置文件
提供测试中可复用的 fixture（测试前置条件）
"""
import pytest
from app.models import User
from app.user_service import UserService
from app.calculator import Calculator


# ==================== User Model Fixtures ====================

@pytest.fixture
def sample_user():
    """创建一个示例用户对象"""
    return User(username="testuser", email="test@example.com", age=25)


@pytest.fixture
def sample_user_no_age():
    """创建一个没有年龄的示例用户对象"""
    return User(username="noage_user", email="noage@example.com")


# ==================== UserService Fixtures ====================

@pytest.fixture
def user_service():
    """创建一个空的用户服务实例"""
    return UserService()


@pytest.fixture
def user_service_with_users():
    """创建一个预填充了用户的用户服务实例"""
    service = UserService()
    service.register("alice", "alice@example.com", age=28)
    service.register("bob", "bob@example.com", age=35)
    service.register("charlie", "charlie@example.com", age=22)
    return service


# ==================== Calculator Fixtures ====================

@pytest.fixture
def calculator():
    """创建一个计算器实例"""
    return Calculator()


@pytest.fixture
def calculator_with_history():
    """创建一个带有计算历史的计算器实例"""
    calc = Calculator()
    calc.add(1, 2)
    calc.subtract(10, 5)
    calc.multiply(3, 4)
    return calc
