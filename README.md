# 自动化测试-agent

## 📋 项目概述

本项目是一个 Python 自动化测试的示例项目，包含一个**用户管理系统**和一个**计算器工具**，并配套了完整的 pytest 自动化测试用例（共 **128 个**）。可作为学习自动化测试的参考资料。

### 项目结构

```
自动化测试-agent/
│
├── app/                       # 源代码目录
│   ├── __init__.py
│   ├── models.py              # 用户模型（User 类）
│   ├── user_service.py        # 用户服务（UserService 类）
│   └── calculator.py          # 计算器工具（Calculator 类）
│
├── tests/                     # 测试代码目录
│   ├── __init__.py
│   ├── conftest.py            # 共享 Fixtures（测试前置条件）
│   ├── test_models.py         # 用户模型测试用例（42个）
│   ├── test_user_service.py   # 用户服务测试用例（51个）
│   └── test_calculator.py     # 计算器测试用例（35个）
│
├── pytest.ini                 # pytest 配置文件
├── requirements.txt           # Python 依赖
└── README.md                  # 项目文档（本文件）
```

---

## 🚀 快速开始

### 环境要求

- Python 3.8+
- pip

### 安装依赖

```bash
cd 自动化测试-agent
pip install -r requirements.txt
```

或者：

```bash
cd 自动化测试-agent
pip install pytest pytest-cov pytest-html
```

### 运行测试

**运行所有测试：**

```bash
cd 自动化测试-agent
python -m pytest
```

**运行测试并查看详细输出：**

```bash
cd 自动化测试-agent
python -m pytest -v
```

**运行指定测试文件：**

```bash
python -m pytest tests/test_models.py -v
python -m pytest tests/test_user_service.py -v
python -m pytest tests/test_calculator.py -v
```

**运行指定测试类：**

```bash
python -m pytest tests/test_models.py::TestValidateEmail -v
```

**运行指定测试方法：**

```bash
python -m pytest tests/test_user_service.py::TestUserRegistration::test_register_success -v
```

**生成测试覆盖率报告：**

```bash
python -m pytest --cov=app tests/ -v
```

**生成 HTML 测试报告：**

```bash
python -m pytest --html=report.html tests/ -v
```

---

## 📦 源代码说明

### 1. 用户模型 (app/models.py)

**`User` 类** — 表示系统中的用户实体。

| 属性 | 类型 | 说明 |
|------|------|------|
| `username` | `str` | 用户名 |
| `email` | `str` | 邮箱地址 |
| `age` | `int \| None` | 年龄（可选） |
| `created_at` | `datetime` | 创建时间（自动设置） |
| `is_active` | `bool` | 是否激活（默认 True） |

**主要方法：**

| 方法 | 说明 |
|------|------|
| `to_dict()` | 将用户对象转为字典 |
| `validate_email(email)` | 静态方法，验证邮箱格式 |
| `validate_username(username)` | 静态方法，验证用户名（3-20位字母/数字/下划线） |
| `validate_age(age)` | 静态方法，验证年龄（0-150整数） |

---

### 2. 用户服务 (app/user_service.py)

**`UserService` 类** — 提供用户管理的业务逻辑。

**`UserServiceError` 类** — 自定义异常。

| 方法 | 说明 |
|------|------|
| `register(username, email, age)` | 注册新用户 |
| `get_user(username)` | 根据用户名获取用户 |
| `get_all_users()` | 获取所有用户列表 |
| `update_email(username, new_email)` | 更新用户邮箱 |
| `deactivate_user(username)` | 停用用户 |
| `activate_user(username)` | 激活用户 |
| `delete_user(username)` | 删除用户 |
| `search_users(keyword)` | 按用户名或邮箱模糊搜索 |
| `get_active_users()` | 获取所有激活状态的用户 |
| `get_inactive_users()` | 获取所有停用状态的用户 |
| `user_count`（属性） | 获取用户总数 |

---

### 3. 计算器 (app/calculator.py)

**`Calculator` 类** — 提供基本数学运算。

**`CalculatorError` 类** — 自定义异常。

| 方法 | 说明 |
|------|------|
| `add(a, b)` | 加法 |
| `subtract(a, b)` | 减法 |
| `multiply(a, b)` | 乘法 |
| `divide(a, b)` | 除法（除零抛异常） |
| `power(base, exponent)` | 幂运算 |
| `modulo(a, b)` | 取模（除零抛异常） |
| `factorial(n)` | 阶乘（仅接受非负整数） |
| `average(numbers)` | 平均值（空列表抛异常） |
| `get_history()` | 获取计算历史 |
| `clear_history()` | 清空计算历史 |

---

## 🧪 测试说明

### 测试技术栈

- **pytest** — 测试框架
- **pytest-cov** — 覆盖率报告
- **pytest-html** — HTML 测试报告

### 测试设计模式

本项目演示了多种 pytest 测试技术和模式：

| 模式 | 说明 | 示例位置 |
|------|------|----------|
| **Fixture** | 共享测试前置条件 | `conftest.py` 中的 `sample_user`、`user_service`、`calculator` |
| **参数化测试** | 使用多组数据运行同一测试 | `test_models.py` 中的 `test_valid_emails`、`test_invalid_usernames` |
| **异常测试** | 验证特定异常被抛出 | `test_user_service.py` 中的 `pytest.raises(UserServiceError)` |
| **边界值测试** | 测试边界情况 | `test_calculator.py` 中的除零、负数、空列表 |
| **近似值断言** | 浮点数精度测试 | `test_calculator.py` 中的 `pytest.approx` |
| **状态验证** | 测试操作对系统状态的改变 | `test_user_service.py` 中的注册后计数增加、删除后计数减少 |
| **不可变性测试** | 确保返回的是副本而非引用 | `test_calculator.py` 中的 `test_history_not_mutable` |

### 测试覆盖率

```
测试文件           测试数量   覆盖模块
─────────────────────────────────────────
test_models.py        42     User 模型（创建、验证、序列化）
test_user_service.py  51     UserService（注册、查询、更新、删除、搜索）
test_calculator.py    35     Calculator（运算、历史、边界、异常）
─────────────────────────────────────────
总计                 128     全部通过 ✅
```

### 各测试类详细说明

#### test_models.py (42 个测试)

| 测试类 | 测试内容 |
|--------|----------|
| `TestUserCreation` | 用户创建、默认值、自动时间戳 |
| `TestUserRepr` | 字符串表示 |
| `TestUserEquality` | 相等性比较、非User对象比较 |
| `TestUserToDict` | 字典转换、键完整性 |
| `TestValidateEmail` | 6个有效 + 9个无效邮箱（参数化） |
| `TestValidateUsername` | 5个有效 + 7个无效用户名（参数化） |
| `TestValidateAge` | 5个有效 + 4个范围异常 + 6个类型异常（参数化） |

#### test_user_service.py (51 个测试)

| 测试类 | 测试内容 |
|--------|----------|
| `TestUserRegistration` | 正常注册、重复检查、无效参数异常 |
| `TestGetUser` | 获取用户、存在/不存在、全部/空列表 |
| `TestUpdateEmail` | 更新邮箱、持久化、冲突、无效格式 |
| `TestDeactivateAndActivateUser` | 激活/停用、重复操作、不存在用户 |
| `TestDeleteUser` | 删除、不存在删除、删除后重新注册 |
| `TestSearchUsers` | 按用户名/邮箱搜索、大小写不敏感、无匹配 |
| `TestActiveInactiveUsers` | 激活/停用用户分类列表 |
| `TestUserCount` | 用户计数变化验证 |

#### test_calculator.py (35 个测试)

| 测试类 | 测试内容 |
|--------|----------|
| `TestBasicOperations` | 加/减/乘/除/幂/取模基本运算 |
| `TestDivisionEdgeCases` | 除零异常、负数除法 |
| `TestFactorial` | 阶乘计算、负数/浮点/字符串/布尔异常 |
| `TestAverage` | 平均值、空列表异常、小数/负数 |
| `TestHistory` | 历史记录、隔离性、清空、不可变性 |
| `TestFloatPrecision` | 浮点数精度（pytest.approx） |
| `TestLargeNumbers` | 大数字运算验证 |
| `TestChainedOperations` | 连续链式计算、历史记录累加 |

---

## 📝 最佳实践总结

### 1. Fixture 共享

将公共的测试前置条件提取到 `conftest.py` 中，避免在每个测试文件中重复定义。

```python
# conftest.py
@pytest.fixture
def user_service():
    return UserService()

@pytest.fixture
def user_service_with_users():
    service = UserService()
    service.register("alice", "alice@example.com", age=28)
    service.register("bob", "bob@example.com", age=35)
    return service
```

### 2. 参数化测试

用 `@pytest.mark.parametrize` 减少重复代码，覆盖更多测试数据：

```python
@pytest.mark.parametrize("email", [
    "user@example.com",
    "user.name@example.com",
    "user+tag@example.com",
])
def test_valid_emails(self, email):
    assert User.validate_email(email) is True
```

### 3. 异常测试

用 `pytest.raises` 验证异常被正确抛出：

```python
with pytest.raises(UserServiceError, match="已被注册"):
    user_service.register("duplicate", "second@example.com")
```

### 4. 测试命名规范

- 测试文件：`test_<模块名>.py`
- 测试类：`Test<功能名>`
- 测试方法：`test_<场景>_<预期结果>`

### 5. 测试隔离性

每个测试方法应独立运行，不依赖其他测试的执行顺序。用 Fixture 确保每次测试都有干净的初始状态。