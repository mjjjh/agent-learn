# 协程
# 一种模式，允许函数在执行过程中暂停，等待外部事件发生，然后继续执行
# 协程函数(async def) 不会执行，返回一个协程对象


# from pip_manage.run import (
#     run,
# )  # 导入的是 run.py 里的函数；`from pip_manage import run` 导入的是 run.py 这个模块

# from pip_manage.request import async_request
import asyncio
import random


def async_delay(duration: int) -> asyncio.Future[int]:
    loop = asyncio.get_event_loop()
    future = loop.create_future()
    loop.call_later(duration, future.set_result, None)
    return future


async def test() -> str:
    print("main begins")
    res1 = await async_delay(1)
    print("获取到第一次的结果:", res1)

    print("delayed")
    res2 = await async_delay(2)
    print("delayed 2", res2)

    return "ok"


# def main() -> None:
#     fut = asyncio.Future()
#     # 2. 创建协程对象
#     coro = test()
#     # 3. 启动协程,类似于生成器的send发送触发下一步,返回一个函数运行的返回值（这里是future）
#     temp_fut = coro.send(None)
#     print(temp_fut)

#     def on_done(future: asyncio.Future):
#         try:
#             f = coro.send(future.result())
#             f.add_done_callback(on_done)
#         except StopIteration as e:
#             # 5. 协程执行完成
#             print("协程执行完成", e)
#             fut.set_result(e.value)
#             loop.stop()

#     # 4. on_done等待await async_delay(1) 的结果完成后才能继续执行下一次触发发送
#     temp_fut.add_done_callback(on_done)


"""main使用asyncio里的Task封装类简化"""
# def main() -> None:
#     task = asyncio.create_task(test())

#     def on_done(task: asyncio.Task):
#         result = task.result()
#         print(result)
#         loop.stop()

#     task.add_done_callback(on_done)


# # 1.开启事件循环
# loop = asyncio.new_event_loop()
# asyncio.set_event_loop(loop)

# loop.call_soon(main)
# loop.run_forever()


"""使用asyncio里的run函数简化主函数，直接调用协程函数"""
"""相当于上面的1.创建并开启事件循环 2.创建Task对象 3.启动协程以及回调"""
# result = asyncio.run(test())  # 内部使用loop.run_until_complete(task)
# print(result)


"""
规范写法
协程都写到main里，main本身也是一个协程
"""


async def main() -> None:
    # result = await test()
    # print(result)
    result = asyncio.create_task(test())
    print(result)


# 运行main协程
asyncio.run(main())


# await 可以等待awaitable对象（如future、task、coroutine等）
# （awaitable对象必须有__await__方法，返回一个可等待对象（如future、task等））
