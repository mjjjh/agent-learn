# class A:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __str__(self):
#         return f"A({self.x}, {self.y})"

#     def __repr__(self):
#         return f"{self.__dict__}"


# a = A("3", "4")
# a.c = 3
# print(repr(a))


# class Config:
#     def __init__(self):
#         # 必须用 object.__setattr__，否则会无限递归
#         # object.__setattr__(self, "_data", {})
#         self._data = {}

#     def __getattr__(self, name):
#         """访问不存在的属性时触发"""
#         if name in self._data:
#             return self._data[name]
#         raise AttributeError(f"'{type(self).__name__}' 对象没有属性 '{name}'")

#     def __setattr__(self, name, value):
#         """设置任意属性时触发"""
#         if name.startswith("_"):
#             # 内部属性直接设置，避免递归
#             object.__setattr__(self, name, value)

#         else:
#             self._data[name] = value

#     def __delattr__(self, name):
#         """删除属性时触发"""
#         if name in self._data:
#             del self._data[name]
#         else:
#             raise AttributeError(f"'{type(self).__name__}' 对象没有属性 '{name}'")

#     def __repr__(self):
#         return f"Config({self._data!r})"


# cfg = Config()
# cfg.debug = True  # 调用 __setattr__
# cfg.port = 8080  # 调用 __setattr__
# print(cfg.debug)  # True —— 调用 __getattr__
# print(cfg.port)  # 8080 —— 调用 __getattr__
# del cfg.debug  # 调用 __delattr__
# print(cfg)  # Config({'port': 8080})

import math
from functools import total_ordering


@total_ordering
class Fraction:
    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ValueError("分母不能为0")

        # 处理负数
        if denominator < 0:
            numerator = -numerator
            denominator = -denominator

        # 约分
        gcd = math.gcd(abs(numerator), abs(denominator))
        numerator //= gcd
        denominator //= gcd
        self.numerator = numerator
        self.denominator = denominator

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(
            self.numerator * other.denominator + self.denominator * other.numerator,
            self.denominator * other.denominator,
        )

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(
            self.numerator * other.denominator - self.denominator * other.numerator,
            self.denominator * other.denominator,
        )

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(
            self.numerator * other.numerator, self.denominator * other.denominator
        )

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(
            self.numerator * other.denominator, self.denominator * other.numerator
        )

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return (
            self.numerator == other.numerator and self.denominator == other.denominator
        )

    def __lt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return self.numerator / self.denominator < other.numerator / other.denominator

    def __float__(self):
        return self.numerator / self.denominator

    def __repr__(self):
        return f"Fraction({self.numerator}, {self.denominator})"


f1 = Fraction(-10, 2)  # 1/2
f2 = Fraction(3, 6)  # 1/3

print(f1 + f2)  # 5/6
print(f1 - f2)  # 1/6
print(f1 * f2)  # 1/6
print(f1 / f2)  # 3/2
print(f1 == f2)  # False
print(f1 > f2)  # True
print(float(f1))  # 0.5
print(str(f1))  # "1/2"
print(repr(f1))  # "Fraction(1, 2)"
