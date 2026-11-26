"""
子类必须要实现某些方法
抽象类: 不能实例化
"""

from abc import ABC, abstractmethod


class One(ABC):
    @abstractmethod
    def one(self):
        pass


class Two(One):
    def one(self):
        pass


# a = One()
a = Two()


# class My_ABCMeta(type):
#     def __new__(cls, name, bases, namespace):
#         # if name == "My_ABC":
#         #     return type.__new__(cls, name, bases, namespace)
#         print(bases)
#         return super().__new__(cls, name, bases, namespace)

#     def __call__(
#         self,
#         *args,
#         **kwargs,
#     ):
#         print("调用 ABC 实例")
#         raise Exception("这是一个 ABC 类,不能实例化")


# class My_ABC(metaclass=My_ABCMeta):
#     pass


# class ConcreteABC(My_ABC):
#     def __init__(self):
#         pass


# print(type(ConcreteABC))


# class Example(ConcreteABC):
#     def __init__(self):
#         pass


# a = Example()
