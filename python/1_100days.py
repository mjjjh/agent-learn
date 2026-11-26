def is_prime(n: int) -> bool:
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    return a * b // gcd(a, b)


def mean(data: list) -> float:
    return sum(data) / len(data)


def var(data: list) -> float:
    a = mean(data)
    return sum(((x - a) ** 2 for x in data)) / (len(data) - 1)


import statistics

statistics.mean([1, 2, 3])
# print(statistics.mean([1, 2, 3]))


fn1 = lambda x: all(x % i for i in range(2, int(x**0.5) + 1))

fn2 = lambda x: (x % i for i in range(2, int(x**0.5) + 1))
# print(fn1(16))
# print(list(fn2(16)))


def f1(x: int) -> callable:
    return lambda y: x + y


b = f1(1)

# print(b(2))


from functools import wraps

import random
import time

from functools import wraps


def orignal_func(func):
    def decorator(wrapper):
        wrapper.__original__ = func
        return wrapper

    return decorator


def record_time(func):
    @orignal_func(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__}执行时间: {end - start:.2f}秒")
        return result

    return wrapper


@record_time
def download(filename):
    print(f"开始下载{filename}.")
    time.sleep(random.random() * 6)
    print(f"{filename}下载完成.")


print(type(record_time))

# # @record_time
# # def upload(filename):
# #     print(f'开始上传{filename}.')
# #     time.sleep(random.random() * 8)
# #     print(f'{filename}上传完成.')


# # # 调用装饰后的函数会记录执行时间
# download('MySQL从删库到跑路.avi')
# # upload('Python从入门到住院.pdf')
# # # 取消装饰器的作用不记录执行时间
# # download.__wrapped__('MySQL必知必会.pdf')
# # upload.__wrapped__('Python从新手到大师.pdf')
# download.__original__('MySQL必知必会.pdf')
# # print(download._riginal__)


from functools import lru_cache

a = int(3)


@lru_cache()
def fib1(n):
    if n in (1, 2):
        return 1
    return fib1(n - 1) + fib1(n - 2)


# for i in range(1, 51):
#     print(i, fib1(i))


print(type(fib1))
