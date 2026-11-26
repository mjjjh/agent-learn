"""装饰器： 接收一个可调用对象作为参数，返回一个新的可调用对象，该对象在调用时会执行原始可调用对象的代码，同时可能添加一些额外的功能。"""

# import time


# def orignal_func(func):
#     print(func)

#     def decorator(wrapper):
#         wrapper.__original__ = func
#         return wrapper

#     return decorator


# def record_time(func):
#     @orignal_func(func)
#     def wrapper(*args, **kwargs):
#         start = time.time()
#         result = func(*args, **kwargs)
#         end = time.time()
#         print(f"{func.__name__}执行时间: {end - start:.2f}秒")
#         return result

#     return wrapper


# print(record_time(lambda x: x**2)(2))

# ### 11111111111
# import time


# def timer(func):
#     def wrapper(*args, **kwargs):
#         start = time.time()
#         result = func(*args, **kwargs)
#         end = time.time()
#         print(f"{func.__name__}执行时间: {end - start:.2f}秒")
#         return result

#     return wrapper


# @timer
# def slow_function():
#     time.sleep(1)
#     return "Done"


# slow_function()
# # 输出：slow_function 执行时间: 1.0012 秒


# # ### 22222222222
# # 实现wraps装饰器，用于不改变函数的名称和注释


# 装饰器： 接收一个可调用对象作为参数，返回一个新的可调用对象，该对象在调用时会执行原始可调用对象的代码，同时可能添加一些额外的功能。


# def wraps(original_func):
#     def wraps_decorator(func):
#         def func_decorator(*args, **kwargs):
#             return func(*args, **kwargs)

#         func_decorator.__name__ = original_func.__name__
#         func_decorator.__doc__ = original_func.__doc__
#         return func_decorator

#     return wraps_decorator


# def my_decorator(func):
#     @wraps(func)
#     def wrapper():
#         print("函数执行前")
#         func()
#         print("函数执行后")

#     return wrapper


# @my_decorator
# def say_hello():
#     """打招呼"""
#     print("Hello!")


# say_hello()
# # 输出：
# # 函数执行前
# # Hello!
# # 函数执行后
# print("name", say_hello.__name__)
# print("doc", say_hello.__doc__)


# ### 33333333333
# def repeat(n):
#     # 你的代码
#     def wrap_decorator(original_func):
#         @wraps(original_func)
#         def func_decorator(*args, **kwargs):
#             for i in range(n):
#                 original_func(*args, **kwargs)

#         return func_decorator

#     return wrap_decorator


# @repeat(3)
# def say_hello(s):
#     print(s)


# say_hello(1)  # 输出: 1 1 1
# print(say_hello.__name__)


# # ### 44444444444
# def cache(func):
#     # 你的代码
#     _cache = {}

#     def wrapper(*args, **kwargs):
#         key = (args, tuple(kwargs.items()))
#         if key not in _cache:
#             _cache[key] = func(*args, **kwargs)
#         return _cache[key]

#     return wrapper


# @cache
# def fibonacci(n):
#     if n < 2:
#         return n
#     return fibonacci(n - 1) + fibonacci(n - 2)


# print(fibonacci(120))  # 应该快速返回结果


# ### 555555555555


def to_dict(cls):
    # 你的代码
    def to_dict_method(self):
        return self.__dict__

    cls.to_dict = to_dict_method
    return cls

    # class Wrapper(cls):
    #     def __init__(self, *args, **kwargs):
    #         self.variables = [*cls.__static_attributes__]
    #         self.values = [*args]
    #         super().__init__(*args, **kwargs)

    #     def to_dict(self):
    #         return dict(zip(self.variables, self.values))

    # return Wrapper


@to_dict
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


p = Point(3, 4)
print(p.to_dict())  # 应该输出: {"x":3, "y":4}
