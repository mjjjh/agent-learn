# def withdraw(balance, amount):
#     if amount > balance:
#         raise ValueError("余额不足")
#     if amount <= 0:
#         raise ValueError("取款金额必须大于零")
#     return balance - amount


# try:
#     withdraw(100, 200)
# except ValueError as e:
#     # print(e)  # 余额不足
#     raise


# class ValidationError(Exception):
#     """参数验证失败"""

#     pass


# class NotFoundError(Exception):
#     """资源不存在"""

#     def __init__(self, resource, resource_id):
#         self.resource = resource
#         self.resource_id = resource_id
#         super().__init__(f"{resource} (id={resource_id}) 不存在")


# # 使用
# def get_user(user_id):
#     if user_id <= 0:
#         raise ValidationError("用户ID必须大于零")
#     # if user_id not in user_database:
#     try:
#         raise NotFoundError("User", user_id)
#     except NotFoundError as e:
#         print(e.args)

#     # return user_database[user_id]


# get_user(100)


# def exception_chains1():
#     # 方式1：直接抛出（无关联）
#     try:
#         raise ValueError("错误A")
#     except ValueError:
#         raise RuntimeError("错误B")  # 隐式关联，__context__ 有值


# def exception_chains2():
#     # 方式2：from 显式关联
#     try:
#         raise ValueError("错误A")
#     except ValueError as e:
#         raise RuntimeError("错误B") from e  # 显式关联，__cause__ 有值


# # 查看区别
# try:
#     exception_chains1()
# except RuntimeError as e:
#     print("隐式关联:", e)
#     print(f"  __cause__: {e.__cause__}")  # None
#     print(f"  __context__: {e.__context__}")  # ValueError

# try:
#     exception_chains2()
# except RuntimeError as e:
#     print("\n显式关联:", e)
#     print(f"  __cause__: {e.__cause__}")  # ValueError
#     print(f"  __context__: {e.__context__}")  # ValueError


###### 作业


####### 1
# def safe_divide(a, b):
#     """
#     安全除法，要求：
#     1. 捕获 ZeroDivisionError，返回 0
#     2. 捕获 TypeError，打印"参数类型错误"并返回 None
#     """
#     # 你的代码
#     try:
#         return a / b
#     except TypeError:
#         print("参数类型错误")
#         return None
#     except ZeroDivisionError:
#         return 0


# print(safe_divide(10, 2))  # 5.0
# print(safe_divide(10, 0))  # 0
# print(safe_divide("10", 2))  # 参数类型错误，None


####### 2
# import time


# def retry(max_attempts, delay=1):
#     """
#     失败重试装饰器
#     如果函数抛出异常，等待 delay 秒后重试，最多重试 max_attempts 次
#     """

#     # 你的代码
#     def wrapper_decorator(func):
#         def func_decorator(*args, **kwargs):
#             for attempt in range(1, max_attempts + 1):
#                 try:
#                     print(f"尝试 {attempt} 次")
#                     return func(*args, **kwargs)
#                 except Exception as e:
#                     if attempt == max_attempts:
#                         raise e
#                     time.sleep(delay)

#         return func_decorator

#     return wrapper_decorator


# @retry(max_attempts=3, delay=1)
# def unstable_function():
#     """模拟不稳定的操作"""
#     import random

#     num = random.randint(1, 100)
#     print(num)
#     if num <= 80:  # 50% 概率失败
#         raise ConnectionError("连接失败")
#     return "成功"


# # 应该能处理失败并重试，最终返回"成功"或抛出最后一次异常
# print(unstable_function())


###### 3
# class InsufficientFundsError(Exception):
#     """余额不足"""

#     def __init__(self, message="余额不足"):
#         super().__init__(message)

#     pass


# class AccountFrozenError(Exception):
#     """账户已冻结"""

#     def __init__(self, message="账户已冻结"):
#         super().__init__(message)

#     pass


# class BankAccount:
#     def __init__(self, balance=0, frozen=False):
#         self.balance = balance
#         self.frozen = frozen

#     def withdraw(self, amount):
#         """
#         取款，要求：
#         1. 如果 frozen=True，抛出 AccountFrozenError
#         2. 如果 amount > balance，抛出 InsufficientFundsError
#         3. 如果 amount <= 0，抛出 ValueError
#         """
#         # 你的代码
#         if self.frozen:
#             raise AccountFrozenError()
#         if amount > self.balance:
#             raise InsufficientFundsError()
#         if amount <= 0:
#             raise ValueError("取款金额必须大于零")
#         self.balance -= amount
#         return self.balance

#     def deposit(self, amount):
#         """
#         存款，要求：
#         1. 如果 frozen=True，抛出 AccountFrozenError
#         2. 如果 amount <= 0，抛出 ValueError
#         """
#         # 你的代码
#         if self.frozen:
#             raise AccountFrozenError()
#         if amount <= 0:
#             raise ValueError("存款金额必须大于零")
#         self.balance += amount
#         return self.balance


# # 测试
# account = BankAccount(100)
# account.deposit(50)  # balance = 150
# account.withdraw(30)  # balance = 120

# # account.withdraw(200)  # InsufficientFundsError
# # account.deposit(-10)  # ValueError

# frozen_account = BankAccount(100, frozen=True)
# frozen_account.withdraw(10)  # AccountFrozenError


###### 4
class APIException(Exception):
    def __init__(self, code, message):
        self.code = code
        self.message = message
        super().__init__(message)


def call_api():
    """模拟API调用，可能抛出各种异常"""
    import random

    errors = [
        ValueError("参数错误"),
        ConnectionError("连接超时"),
        TimeoutError("请求超时"),
        RuntimeError("服务器内部错误"),
    ]
    raise random.choice(errors)


def robust_api_call():
    """
    调用 call_api()，将各种异常转换为 APIException：
    - ValueError → APIException(400, "参数错误")
    - ConnectionError/TimeoutError → APIException(503, "服务不可用")
    - 其他异常 → APIException(500, "服务器内部错误")
    """
    # 你的代码
    try:
        call_api()
    except ValueError as e:
        raise APIException(400, str(e)) from e
    except (ConnectionError, TimeoutError) as e:
        raise APIException(503, str(e)) from e
    except Exception as e:
        raise APIException(500, str(e)) from e


robust_api_call()
