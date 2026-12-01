import asyncio
from coroutine_homework_1 import async_delay
from coroutine_homework_1 import gather


class Event:
    # 你的代码
    def __init__(self):
        self.fut = asyncio.get_running_loop().create_future()

    def set(self):
        self.fut.set_result(None)

    def wait(self):
        return self.fut


async def test():
    event = Event()

    async def waiter():
        print("waiter: 开始等待")
        await event.wait()
        print("waiter: 被唤醒")

    async def setter():
        print("setter: 1秒后设置事件")
        await async_delay(1)
        event.set()
        print("setter: 事件已设置")

    await gather(waiter(), setter())


asyncio.run(test())

# 预期结果：
""" 
waiter: 开始等待
setter: 1秒后设置事件
setter: 事件已设置
waiter: 被唤醒 
"""
