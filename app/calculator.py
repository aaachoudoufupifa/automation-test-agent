"""
计算器工具模块 - 提供基本的数学运算功能
"""
from typing import List


class CalculatorError(Exception):
    """计算器自定义异常"""
    pass


class Calculator:
    """计算器类，提供基本数学运算"""

    def __init__(self):
        self.history: List[str] = []

    def add(self, a: float, b: float) -> float:
        """加法"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a: float, b: float) -> float:
        """减法"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def multiply(self, a: float, b: float) -> float:
        """乘法"""
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result

    def divide(self, a: float, b: float) -> float:
        """除法"""
        if b == 0:
            raise CalculatorError("除数不能为零")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result

    def power(self, base: float, exponent: float) -> float:
        """幂运算"""
        result = base ** exponent
        self.history.append(f"{base} ^ {exponent} = {result}")
        return result

    def modulo(self, a: float, b: float) -> float:
        """取模运算"""
        if b == 0:
            raise CalculatorError("除数不能为零")
        result = a % b
        self.history.append(f"{a} % {b} = {result}")
        return result

    def get_history(self) -> List[str]:
        """获取计算历史"""
        return self.history.copy()

    def clear_history(self):
        """清空计算历史"""
        self.history.clear()

    def average(self, numbers: List[float]) -> float:
        """计算平均值"""
        if not numbers:
            raise CalculatorError("列表不能为空")
        return sum(numbers) / len(numbers)

    def factorial(self, n: int) -> int:
        """计算阶乘"""
        if not isinstance(n, int) or isinstance(n, bool):
            raise CalculatorError("阶乘只接受整数")
        if n < 0:
            raise CalculatorError("阶乘不接受负数")
        if n == 0 or n == 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
