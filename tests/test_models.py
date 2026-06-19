"""
用户模型 (User) 的自动化测试用例
覆盖：对象创建、属性验证、序列化、邮箱/用户名/年龄校验
"""
import pytest
from datetime import datetime
from app.models import User


class TestUserCreation:
    """测试用户对象的创建"""

    def test_create_user_with_all_fields(self, sample_user):
        """测试创建包含所有字段的用户"""
        assert sample_user.username == "testuser"
        assert sample_user.email == "test@example.com"
        assert sample_user.age == 25
        assert sample_user.is_active is True
        assert isinstance(sample_user.created_at, datetime)

    def test_create_user_without_age(self, sample_user_no_age):
        """测试创建不包含年龄的用户"""
        assert sample_user_no_age.username == "noage_user"
        assert sample_user_no_age.email == "noage@example.com"
        assert sample_user_no_age.age is None

    def test_user_default_is_active(self):
        """测试用户默认为激活状态"""
        user = User("active_user", "active@test.com")
        assert user.is_active is True

    def test_user_created_at_is_set(self):
        """测试创建时间自动设置"""
        before = datetime.now()
        user = User("time_user", "time@test.com")
        after = datetime.now()
        assert before <= user.created_at <= after


class TestUserRepr:
    """测试用户对象的字符串表示"""

    def test_user_repr(self, sample_user):
        """测试 __repr__ 方法"""
        expected = "User(username='testuser', email='test@example.com')"
        assert repr(sample_user) == expected


class TestUserEquality:
    """测试用户对象的相等性比较"""

    def test_equal_users(self):
        """测试相同用户名和邮箱的用户相等"""
        user1 = User("same_user", "same@test.com", age=20)
        user2 = User("same_user", "same@test.com", age=30)
        assert user1 == user2

    def test_different_username(self):
        """测试不同用户名的用户不相等"""
        user1 = User("user_a", "same@test.com")
        user2 = User("user_b", "same@test.com")
        assert user1 != user2

    def test_different_email(self):
        """测试不同邮箱的用户不相等"""
        user1 = User("same_user", "email_a@test.com")
        user2 = User("same_user", "email_b@test.com")
        assert user1 != user2

    def test_compare_with_non_user(self):
        """测试与非User对象的比较"""
        user = User("test", "test@test.com")
        assert user != "not a user"
        assert user != 123
        assert user != None


class TestUserToDict:
    """测试用户对象转字典"""

    def test_to_dict_with_age(self, sample_user):
        """测试包含年龄的用户转字典"""
        result = sample_user.to_dict()
        assert result["username"] == "testuser"
        assert result["email"] == "test@example.com"
        assert result["age"] == 25
        assert result["is_active"] is True
        assert "created_at" in result

    def test_to_dict_without_age(self, sample_user_no_age):
        """测试不包含年龄的用户转字典"""
        result = sample_user_no_age.to_dict()
        assert result["age"] is None

    def test_to_dict_keys(self, sample_user):
        """测试字典包含所有必要的键"""
        result = sample_user.to_dict()
        expected_keys = {"username", "email", "age", "is_active", "created_at"}
        assert set(result.keys()) == expected_keys


class TestValidateEmail:
    """测试邮箱验证"""

    @pytest.mark.parametrize("email", [
        "user@example.com",
        "user.name@example.com",
        "user+tag@example.com",
        "user123@test.co",
        "a@b.cd",
        "test_email@domain.org",
    ])
    def test_valid_emails(self, email):
        """测试有效的邮箱地址"""
        assert User.validate_email(email) is True

    @pytest.mark.parametrize("email", [
        "",
        "invalid",
        "user@",
        "@example.com",
        "user@.com",
        "user@example.",
        "user@example.c",
        "user example.com",
        "user@@example.com",
    ])
    def test_invalid_emails(self, email):
        """测试无效的邮箱地址"""
        assert User.validate_email(email) is False


class TestValidateUsername:
    """测试用户名验证"""

    @pytest.mark.parametrize("username", [
        "abc",                  # 最短3个字符
        "user_name",            # 包含下划线
        "User123",              # 包含大写和数字
        "a" * 20,               # 最长20个字符
        "test_user_001",        # 常见格式
    ])
    def test_valid_usernames(self, username):
        """测试有效的用户名"""
        assert User.validate_username(username) is True

    @pytest.mark.parametrize("username", [
        "",                     # 空字符串
        "ab",                   # 太短（2个字符）
        "a" * 21,               # 太长（21个字符）
        "user name",            # 包含空格
        "user@name",            # 包含特殊字符
        "用户名",                # 中文字符
        "user-name",            # 包含连字符
    ])
    def test_invalid_usernames(self, username):
        """测试无效的用户名"""
        assert User.validate_username(username) is False


class TestValidateAge:
    """测试年龄验证"""

    @pytest.mark.parametrize("age", [0, 1, 18, 100, 150])
    def test_valid_ages(self, age):
        """测试有效的年龄"""
        assert User.validate_age(age) is True

    @pytest.mark.parametrize("age", [-1, -100, 151, 200])
    def test_invalid_age_range(self, age):
        """测试超出范围的年龄"""
        assert User.validate_age(age) is False

    @pytest.mark.parametrize("age", [18.5, "25", True, False, None, [18]])
    def test_invalid_age_type(self, age):
        """测试非整数类型的年龄"""
        assert User.validate_age(age) is False
