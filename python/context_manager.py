# with 表达式 as 变量名:
#     代码块

# # 等效于
# 变量名 = 表达式.__enter__()
# try:
#     代码块
# except Exception as e:
#     stopPropagation = 变量名.__exit__(type(e), e, e.__traceback__)
#     if not stopPropagation:
#         raise
# else:
#     变量名.__exit__(None, None, None)
"""上下文管理器： 用于管理资源的获取和释放，确保在使用资源时不会忘记释放。"""

"""
上下文管理器的实现：
1. 实现__enter__方法，用于获取资源。
2. 实现__exit__方法，用于释放资源。
"""
# import os

# print(os.getcwd())
# # print(os.listdir())

# with open("1.py", "r") as f:
#     content = f.read()
#     print(content)


class SuppressError:
    """忽略指定类型的异常"""

    def __init__(self, *exception_types):
        self.exception_types = exception_types

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None and issubclass(exc_type, self.exception_types):
            print(f"捕获并忽略异常: {exc_type.__name__}: {exc_val}")
            return True  # 返回 True，异常被处理，不再传播
        return False  # 不处理其他异常


from contextlib import contextmanager

"""
必须要 yield 分割代码块，将代码块分为进入上下文和退出上下文两部分
必须要有try-except语句
"""


@contextmanager
def suppress_error(*exception_types):
    """忽略指定类型的异常"""
    try:
        yield
    except Exception as e:
        if isinstance(e, exception_types):
            print(f"捕获并忽略异常: {e.__class__.__name__}: {e}")
        else:
            raise
    else:
        print("没有异常")


# # 使用
# with SuppressError(ZeroDivisionError):
#     result = 1 / 0  # 不会报错
#     print("这行不会执行")

# print("程序继续执行")  # 正常执行


# with suppress_error(ZeroDivisionError):
#     result = 1 / 0  # 不会报错
#     # raise Exception("这是一个异常")
#     print("这行不会执行")
# print("程序继续执行")  # 正常执行


# 作业
# 1
from contextlib import contextmanager
import time


@contextmanager
def timer(name):
    """记录代码块执行时间"""
    start = time.time()
    try:
        yield
    finally:
        end = time.time()
        print(f"{name} 耗时: {end - start:.4f}秒")


# # 使用
# with timer("数据处理"):
#     import time

#     time.sleep(1)
#     print("处理完成")
# # 处理完成
# # 数据处理 耗时: 1.0012 秒


# 2
from contextlib import contextmanager


@contextmanager
def TempDirectory():
    """创建临时目录"""
    try:
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as tmp_dir:
            yield tmp_dir
    except Exception as e:
        print(f"创建临时目录失败: {e}")
        raise e


# with TempDirectory() as tmp_dir:
#     print(f"临时目录: {tmp_dir}")
#     # 可以在这个目录中创建文件
#     # 离开 with 块时，目录及其内容自动删除

# print("临时目录已清理")


# 3


@contextmanager
def retry(func, *exception_types, max_attempts=3):
    """重试执行函数，直到成功或超过最大重试次数"""
    attempts = 0
    while attempts < max_attempts:
        try:
            yield func()
            break  # 成功，跳出循环
        except Exception as e:
            if isinstance(e, exception_types):
                print(f"重试 {attempts + 1}/{max_attempts} 失败: {e}")
                attempts += 1
            else:
                raise
    else:
        raise Exception(f"函数 {func.__name__} 执行 {max_attempts} 次均失败")


def fn():
    raise Exception("这是一个 Exception")


# with retry(fn, ValueError) as result:
#     print(result)


# 4
from contextlib import contextmanager


@contextmanager
def demo():
    print("进入")
    yield
    print("正常退出")


# with demo():
#     print("执行中")
#     raise ValueError("出错了")
#     print("这行不会执行")


@contextmanager
def demo():
    print("进入")
    try:
        yield
    except Exception as e:
        print(f"捕获异常: {e}")
    finally:
        print("清理")


with demo():
    print("执行中")
    raise ValueError("出错了")
