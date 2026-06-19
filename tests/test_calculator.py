"""
计算器 (Calculator) 的自动化测试用例
覆盖：基本运算、边界情况、异常处理、历史记录
"""
import pytest
from app.calculator import Calculator, CalculatorError


class TestBasicOperations:
    """测试基本数学运算"""

    def test_add(self, calculator):
        """测试加法"""
        assert calculator.add(3, 5) == 8
        assert calculator.add(-1, 1) == 0
        assert calculator.add(0, 0) == 0

    def test_subtract(self, calculator):
        """测试减法"""
        assert calculator.subtract(10, 3) == 7
        assert calculator.subtract(5, 10) == -5
        assert calculator.subtract(0, 0) == 0

    def test_multiply(self, calculator):
        """测试乘法"""
        assert calculator.multiply(4, 5) == 20
        assert calculator.multiply(0, 100) == 0
        assert calculator.multiply(-3, 4) == -12

    def test_divide(self, calculator):
        """测试除法"""
        assert calculator.divide(10, 2) == 5
        assert calculator.divide(7, 2) == 3.5
        assert calculator.divide(0, 5) == 0

    def test_power(self, calculator):
        """测试幂运算"""
        assert calculator.power(2, 3) == 8
        assert calculator.power(5, 0) == 1
        assert calculator.power(4, 0.5) == 2.0

    def test_modulo(self, calculator):
        """测试取模运算"""
        assert calculator.modulo(10, 3) == 1
        assert calculator.modulo(17, 5) == 2
        assert calculator.modulo(0, 5) == 0


class TestDivisionEdgeCases:
    """测试除法的边界情况"""

    def test_divide_by_zero(self, calculator):
        """测试除数为零抛出异常"""
        with pytest.raises(CalculatorError, match="不能为零"):
            calculator.divide(10, 0)

    def test_modulo_by_zero(self, calculator):
        """测试取模时除数为零抛出异常"""
        with pytest.raises(CalculatorError, match="不能为零"):
            calculator.modulo(10, 0)

    def test_divide_negative(self, calculator):
        """测试负数除法"""
        assert calculator.divide(-10, 2) == -5
        assert calculator.divide(10, -2) == -5
        assert calculator.divide(-10, -2) == 5


class TestFactorial:
    """测试阶乘运算"""

    def test_factorial_zero(self, calculator):
        """测试0! = 1"""
        assert calculator.factorial(0) == 1

    def test_factorial_one(self, calculator):
        """测试1! = 1"""
        assert calculator.factorial(1) == 1

    def test_factorial_small_numbers(self, calculator):
        """测试小数字的阶乘"""
        assert calculator.factorial(5) == 120
        assert calculator.factorial(7) == 5040
        assert calculator.factorial(10) == 3628800

    def test_factorial_negative(self, calculator):
        """测试负数阶乘抛出异常"""
        with pytest.raises(CalculatorError, match="不接受负数"):
            calculator.factorial(-1)

    def test_factorial_float(self, calculator):
        """测试浮点数阶乘抛出异常"""
        with pytest.raises(CalculatorError, match="只接受整数"):
            calculator.factorial(5.5)

    def test_factorial_string(self, calculator):
        """测试字符串阶乘抛出异常"""
        with pytest.raises(CalculatorError, match="只接受整数"):
            calculator.factorial("5")

    def test_factorial_boolean(self, calculator):
        """测试布尔值阶乘抛出异常（bool是int的子类）"""
        with pytest.raises(CalculatorError, match="只接受整数"):
            calculator.factorial(True)


class TestAverage:
    """测试平均值计算"""

    def test_average_positive_numbers(self, calculator):
        """测试正数的平均值"""
        assert calculator.average([1, 2, 3, 4, 5]) == 3.0

    def test_average_single_number(self, calculator):
        """测试单个数字的平均值"""
        assert calculator.average([42]) == 42.0

    def test_average_empty_list(self, calculator):
        """测试空列表抛异常"""
        with pytest.raises(CalculatorError, match="不能为空"):
            calculator.average([])

    def test_average_with_decimals(self, calculator):
        """测试带小数的平均值"""
        assert calculator.average([1.5, 2.5, 3.0]) == pytest.approx(2.33333, rel=1e-4)

    def test_average_negative_numbers(self, calculator):
        """测试负数的平均值"""
        assert calculator.average([-5, 0, 5]) == 0.0


class TestHistory:
    """测试计算历史记录功能"""

    def test_history_after_operations(self, calculator_with_history):
        """测试运算后历史记录中有三条记录"""
        history = calculator_with_history.get_history()
        assert len(history) == 3
        assert "1 + 2 = 3" in history[0]
        assert "10 - 5 = 5" in history[1]
        assert "3 * 4 = 12" in history[2]

    def test_history_isolation(self, calculator):
        """测试不同计算器的历史记录相互独立"""
        calculator.add(1, 2)
        calc2 = Calculator()
        assert len(calc2.get_history()) == 0
        calc2.add(10, 20)
        assert len(calculator.get_history()) == 1

    def test_clear_history(self, calculator_with_history):
        """测试清空历史记录"""
        assert len(calculator_with_history.get_history()) == 3
        calculator_with_history.clear_history()
        assert len(calculator_with_history.get_history()) == 0

    def test_history_not_mutable(self, calculator_with_history):
        """测试返回的历史记录是副本，修改副本不影响原对象"""
        history = calculator_with_history.get_history()
        history.append("fake entry")
        assert len(calculator_with_history.get_history()) == 3

    def test_empty_history(self, calculator):
        """测试新计算器的历史记录为空"""
        assert calculator.get_history() == []


class TestFloatPrecision:
    """测试浮点数运算精度"""

    def test_add_floats(self, calculator):
        """测试浮点数加法"""
        result = calculator.add(0.1, 0.2)
        assert result == pytest.approx(0.3, rel=1e-10)

    def test_divide_floats(self, calculator):
        """测试浮点数除法"""
        result = calculator.divide(1, 3)
        assert result == pytest.approx(0.33333, rel=1e-4)

    def test_power_float_exponent(self, calculator):
        """测试浮点指数"""
        result = calculator.power(9, 0.5)
        assert result == pytest.approx(3.0, rel=1e-10)


class TestLargeNumbers:
    """测试大数字运算"""

    def test_add_large_numbers(self, calculator):
        """测试大数字加法"""
        assert calculator.add(10**12, 10**12) == 2 * 10**12

    def test_multiply_large_numbers(self, calculator):
        """测试大数字乘法"""
        assert calculator.multiply(10**6, 10**6) == 10**12

    def test_power_large_base(self, calculator):
        """测试大底数的幂运算"""
        assert calculator.power(10, 10) == 10**10

    def test_factorial_large(self, calculator):
        """测试大数字的阶乘"""
        assert calculator.factorial(20) == 2432902008176640000


class TestChainedOperations:
    """测试连续运算"""

    def test_chained_operations(self, calculator):
        """测试连续运算： (2 + 3) * 4 - 5 / 1"""
        add_result = calculator.add(2, 3)
        mul_result = calculator.multiply(add_result, 4)
        sub_result = calculator.subtract(mul_result, 5)
        div_result = calculator.divide(sub_result, 1)
        assert div_result == 15

    def test_chained_history_length(self, calculator):
        """测试连续运算后历史记录"""
        calculator.add(1, 2)
        calculator.multiply(calculator.add(3, 4), 2)
        assert len(calculator.get_history()) == 3
