"""
用户服务 (UserService) 的自动化测试用例
覆盖：注册、查询、更新、删除、激活/停用、搜索等业务逻辑
"""
import pytest
from app.user_service import UserService, UserServiceError
from app.models import User


class TestUserRegistration:
    """测试用户注册功能"""

    def test_register_success(self, user_service):
        """测试正常注册用户"""
        user = user_service.register("newuser", "new@example.com", age=25)
        assert isinstance(user, User)
        assert user.username == "newuser"
        assert user.email == "new@example.com"
        assert user.age == 25
        assert user.is_active is True

    def test_register_without_age(self, user_service):
        """测试注册用户不提供年龄"""
        user = user_service.register("noage", "noage@example.com")
        assert user.age is None

    def test_register_increases_user_count(self, user_service):
        """测试注册后用户数量增加"""
        assert user_service.user_count == 0
        user_service.register("user1", "user1@example.com")
        assert user_service.user_count == 1
        user_service.register("user2", "user2@example.com")
        assert user_service.user_count == 2

    def test_register_duplicate_username(self, user_service):
        """测试注册重复的用户名"""
        user_service.register("duplicate", "first@example.com")
        with pytest.raises(UserServiceError, match="已被注册"):
            user_service.register("duplicate", "second@example.com")

    def test_register_duplicate_email(self, user_service):
        """测试注册重复的邮箱"""
        user_service.register("user_one", "same@example.com")
        with pytest.raises(UserServiceError, match="已被使用"):
            user_service.register("user_two", "same@example.com")

    def test_register_invalid_username_too_short(self, user_service):
        """测试用户名太短"""
        with pytest.raises(UserServiceError, match="无效的用户名"):
            user_service.register("ab", "valid@example.com")

    def test_register_invalid_username_special_chars(self, user_service):
        """测试用户名包含特殊字符"""
        with pytest.raises(UserServiceError, match="无效的用户名"):
            user_service.register("user@name", "valid@example.com")

    def test_register_invalid_email(self, user_service):
        """测试无效的邮箱"""
        with pytest.raises(UserServiceError, match="无效的邮箱地址"):
            user_service.register("validuser", "invalid-email")

    def test_register_invalid_age(self, user_service):
        """测试无效的年龄"""
        with pytest.raises(UserServiceError, match="无效的年龄"):
            user_service.register("validuser", "valid@example.com", age=-5)

    def test_register_age_not_integer(self, user_service):
        """测试年龄不是整数"""
        with pytest.raises(UserServiceError, match="无效的年龄"):
            user_service.register("validuser", "valid@example.com", age="twenty")


class TestGetUser:
    """测试查询用户功能"""

    def test_get_existing_user(self, user_service_with_users):
        """测试获取已存在的用户"""
        user = user_service_with_users.get_user("alice")
        assert user is not None
        assert user.username == "alice"
        assert user.email == "alice@example.com"

    def test_get_nonexistent_user(self, user_service_with_users):
        """测试获取不存在的用户返回None"""
        user = user_service_with_users.get_user("nonexistent")
        assert user is None

    def test_get_all_users(self, user_service_with_users):
        """测试获取所有用户"""
        users = user_service_with_users.get_all_users()
        assert len(users) == 3
        usernames = [u.username for u in users]
        assert "alice" in usernames
        assert "bob" in usernames
        assert "charlie" in usernames

    def test_get_all_users_empty(self, user_service):
        """测试空服务获取所有用户返回空列表"""
        users = user_service.get_all_users()
        assert users == []


class TestUpdateEmail:
    """测试更新邮箱功能"""

    def test_update_email_success(self, user_service_with_users):
        """测试正常更新邮箱"""
        user = user_service_with_users.update_email("alice", "alice_new@example.com")
        assert user.email == "alice_new@example.com"

    def test_update_email_persists(self, user_service_with_users):
        """测试更新邮箱后重新获取用户验证"""
        user_service_with_users.update_email("alice", "updated@example.com")
        user = user_service_with_users.get_user("alice")
        assert user.email == "updated@example.com"

    def test_update_email_nonexistent_user(self, user_service_with_users):
        """测试更新不存在用户的邮箱"""
        with pytest.raises(UserServiceError, match="不存在"):
            user_service_with_users.update_email("nobody", "new@example.com")

    def test_update_email_invalid_format(self, user_service_with_users):
        """测试更新为无效格式的邮箱"""
        with pytest.raises(UserServiceError, match="无效的邮箱地址"):
            user_service_with_users.update_email("alice", "not-an-email")

    def test_update_email_already_used(self, user_service_with_users):
        """测试更新为其他用户已使用的邮箱"""
        with pytest.raises(UserServiceError, match="已被其他用户使用"):
            user_service_with_users.update_email("alice", "bob@example.com")

    def test_update_email_same_as_current(self, user_service_with_users):
        """测试更新为当前相同的邮箱（应该成功）"""
        user = user_service_with_users.update_email("alice", "alice@example.com")
        assert user.email == "alice@example.com"


class TestDeactivateAndActivateUser:
    """测试用户激活和停用功能"""

    def test_deactivate_user(self, user_service_with_users):
        """测试停用用户"""
        user = user_service_with_users.deactivate_user("alice")
        assert user.is_active is False

    def test_deactivate_already_inactive(self, user_service_with_users):
        """测试停用已经停用的用户"""
        user_service_with_users.deactivate_user("alice")
        with pytest.raises(UserServiceError, match="已经是停用状态"):
            user_service_with_users.deactivate_user("alice")

    def test_deactivate_nonexistent_user(self, user_service_with_users):
        """测试停用不存在的用户"""
        with pytest.raises(UserServiceError, match="不存在"):
            user_service_with_users.deactivate_user("nobody")

    def test_activate_user(self, user_service_with_users):
        """测试激活用户"""
        user_service_with_users.deactivate_user("bob")
        user = user_service_with_users.activate_user("bob")
        assert user.is_active is True

    def test_activate_already_active(self, user_service_with_users):
        """测试激活已经是激活状态的用户"""
        with pytest.raises(UserServiceError, match="已经是激活状态"):
            user_service_with_users.activate_user("alice")

    def test_activate_nonexistent_user(self, user_service_with_users):
        """测试激活不存在的用户"""
        with pytest.raises(UserServiceError, match="不存在"):
            user_service_with_users.activate_user("nobody")


class TestDeleteUser:
    """测试删除用户功能"""

    def test_delete_user_success(self, user_service_with_users):
        """测试正常删除用户"""
        result = user_service_with_users.delete_user("bob")
        assert result is True
        assert user_service_with_users.get_user("bob") is None
        assert user_service_with_users.user_count == 2

    def test_delete_nonexistent_user(self, user_service_with_users):
        """测试删除不存在的用户"""
        with pytest.raises(UserServiceError, match="不存在"):
            user_service_with_users.delete_user("nobody")

    def test_delete_then_register_same_username(self, user_service_with_users):
        """测试删除后可以用同一用户名重新注册"""
        user_service_with_users.delete_user("alice")
        user = user_service_with_users.register("alice", "new_alice@example.com")
        assert user.username == "alice"
        assert user.email == "new_alice@example.com"


class TestSearchUsers:
    """测试搜索用户功能"""

    def test_search_by_username(self, user_service_with_users):
        """测试按用户名搜索"""
        results = user_service_with_users.search_users("ali")
        assert len(results) == 1
        assert results[0].username == "alice"

    def test_search_by_email(self, user_service_with_users):
        """测试按邮箱搜索"""
        results = user_service_with_users.search_users("bob@")
        assert len(results) == 1
        assert results[0].username == "bob"

    def test_search_case_insensitive(self, user_service_with_users):
        """测试搜索不区分大小写"""
        results = user_service_with_users.search_users("ALICE")
        assert len(results) == 1

    def test_search_multiple_results(self, user_service_with_users):
        """测试搜索返回多个结果（所有用户都包含 'example.com'）"""
        results = user_service_with_users.search_users("example.com")
        assert len(results) == 3

    def test_search_no_results(self, user_service_with_users):
        """测试搜索无匹配结果"""
        results = user_service_with_users.search_users("zzz_no_match")
        assert len(results) == 0


class TestActiveInactiveUsers:
    """测试获取激活/停用用户列表"""

    def test_all_users_active_by_default(self, user_service_with_users):
        """测试默认所有用户都是激活状态"""
        active = user_service_with_users.get_active_users()
        inactive = user_service_with_users.get_inactive_users()
        assert len(active) == 3
        assert len(inactive) == 0

    def test_get_active_and_inactive_users(self, user_service_with_users):
        """测试停用部分用户后的列表"""
        user_service_with_users.deactivate_user("alice")
        user_service_with_users.deactivate_user("bob")

        active = user_service_with_users.get_active_users()
        inactive = user_service_with_users.get_inactive_users()

        assert len(active) == 1
        assert active[0].username == "charlie"
        assert len(inactive) == 2
        inactive_names = [u.username for u in inactive]
        assert "alice" in inactive_names
        assert "bob" in inactive_names


class TestUserCount:
    """测试用户计数"""

    def test_initial_count_is_zero(self, user_service):
        """测试初始用户数为0"""
        assert user_service.user_count == 0

    def test_count_after_registrations(self, user_service_with_users):
        """测试注册后用户数"""
        assert user_service_with_users.user_count == 3

    def test_count_after_deletion(self, user_service_with_users):
        """测试删除后用户数减少"""
        user_service_with_users.delete_user("alice")
        assert user_service_with_users.user_count == 2
