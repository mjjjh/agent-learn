import asyncio
import inspect

loop = asyncio.new_event_loop()
# print(asyncio.Future(loop=loop))
fut = loop.create_future()  # 通过事件循环对象创建Future

# print(inspect.getsource(loop.create_future))

# print(fut.done())

fut.set_result("result")
# print(fut.done(), fut.result())

# fut.set_exception(TypeError("测试异常"))
# print(fut.done(), fut.exception())
# print(fut.result())  # 此时获取result会引发异常


# fut.cancel("不等了")
# print(fut.done(), fut.cancelled())
# # print(fut.result())  # 获取结果会引发CancelledError异常
# print(fut.exception())  # 获取异常结果同样会引发CancelledError异常

"""
回调不会马上调用
是放到事件循环的ready队列中，等待事件循环调度执行
"""
fut.add_done_callback(lambda f: print(f.result()))

# # 注册回调
# def on_done(f: asyncio.Future) -> None:
#     try:
#         print(f"Future完成，结果：{f.result()}")
#     except Exception as e:
#         print(f"Future完成，但发生异常：{e}")


# # 注册回调函数
# # 该回调函数会被放到事件循环的ready队列中，等待事件循环调度执行
# fut.add_done_callback(on_done)

# loop._run_once()   # 这里触发一次事件循环调度


"""
事件循环入口函数模式,
异步是在同一个事件循环里
"""

# import asyncio


def run(func):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.call_soon(func)
    loop.run_forever()


# 作业
# 1
import asyncio


def async_delay(duration: int):
    loop = asyncio.get_event_loop()
    future = loop.create_future()

    loop.call_later(duration, future.set_result, None)
    return future


def main():
    async_delay(2).add_done_callback(lambda _: print("2 seconds have passed"))
    print("不影响其他代码的执行")


run(main)
