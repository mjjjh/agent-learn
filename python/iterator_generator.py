class MyIterator:
    """
    迭代器是实现了__iter__和__next__方法的对象
    """

    def __init__(self):
        self.index = 0

    def __iter__(self):
        """
        要求：必须返回迭代器
        基本情况下，返回迭代器本身
        """

        return self

    def __next__(self):
        """
        要求：必须返回下一个元素
        基本情况下，返回下一个元素
        """
        self.index += 1
        return self.index


# a = MyIterator()
# print(next(a))


class Fib:
    """
    迭代器
    """

    def __init__(self):
        self.pre = 0
        self.cur = 1

    def __iter__(self):
        return self

    def __next__(self):
        ret = self.cur
        self.pre, self.cur = self.cur, self.pre + self.cur
        return ret


class FibIterator:
    """
    可迭代对象
    只要一个对象实现__iter__方法，且返回一个迭代器，则他就是可迭代对象
    """

    def __iter__(self):
        return Fib()


# a = Fib()
# for i in range(60):
#     print(next(a))

# fib = FibIterator()
# it = fib.__iter__()
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# # it = fib.__iter__()
# it = iter(fib)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))


# eles = [1, 2, 3]
# print(hasattr(eles, "__iter__"), hasattr(eles, "__next__"))
# it = iter(eles)
# print(it)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))


class DownCountIterator:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return self

    def __next__(self):
        ret = self.start
        self.start -= 1
        if self.start < 0:
            raise StopIteration()
        return ret
        # raise StopIteration()


class DownCountIterable:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return DownCountIterator(self.start)


# cd = DownCountIterable(5)

# iterator = iter(cd)
# print(next(iterator))  # 5
# print(next(iterator))  # 4
# print(next(iterator))  # 3
# print(next(iterator))  # 2
# print(next(iterator))  # 1
# print(next(iterator))  # 0
# # print(next(iterator))  # StopIteration!


# a = iter(range(5))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))  # StopIteration!

# print(list(DownCountIterator(5)))
# print(list(DownCountIterator(5)))


# 生成器
"""
生成器函数返回的是迭代器
"""


def generator():
    for i in range(5):
        yield i


# a = generator()
# print(a)

# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(generator()))  # StopIteration!


def sub_generator():
    yield 1
    yield 2


def main_generator():
    """
    链式调用
    """
    yield "开始"
    # for value in sub_generator():
    #     yield value
    yield from sub_generator()
    yield "结束"


# for value in main_generator():
#     print(value)


def calculator():
    total = 0
    while True:
        x = yield total  # yield 返回当前总数，并接收新值
        print(x, "-----")
        if x is None:
            break
        print(x, "-----")
        total += x


# calc = calculator()
# print(next(calc))  # 输出: 0 (启动)
# print(calc.send(10))  # 输出: 10 (发送10，累加后返回)
# print(next(calc))
# print(calc.send(20))  # 输出: 30
# print(calc.send(5))  # 输出: 35

"""
推导式
"""
squares = [x**2 for x in range(10)]
# print(len(squares))


"""
生成器表达式
"""
squares_gen = (x**2 for x in range(10))
# print(len(squares_gen)) # Error
# for i in squares_gen:
#     print(i)
#     if i > 1000000000:
#         break
# print(type(squares_gen))  # <class 'generator'>


# 作业
# 1
def flatten(nested_list):
    # 你的代码
    for item in nested_list:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


nested = [1, [2, [3, 4], 5], 6, [7, 8]]
# print(list(flatten(nested)))
# # [1, 2, 3, 4, 5, 6, 7, 8]
# a = flatten(nested)
# print(next(a))
# print(next(a))
# print(next(a))


# 2
def paginated_query(total_items, page_size):
    """
    模拟分页查询
    total_items: 总数据量
    page_size: 每页大小
    每次 yield 返回一页数据（列表）
    """
    # 你的代码
    if total_items <= 0:
        yield []
        return
    if page_size <= 0:
        page_size = 10
    for start in range(0, total_items, page_size):
        end = min(start + page_size, total_items)
        yield list(range(start, end))


for page in paginated_query(25, 10):
    print(page)
# [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# [10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
# [20, 21, 22, 23, 24]


# 3
def generator():
    print("准备 yield 1")
    yield 1
    print("准备 yield 2")
    yield 2
    print("准备 yield 3")
    yield 3
    print("生成器结束")


# g = generator()
# print("生成器已创建")
# print(next(g))
# print("---")
# print(next(g))
# print("---")
# g.close()
# print("生成器已关闭")
# print(next(g))


# print(["x" for _ in range(10)])
