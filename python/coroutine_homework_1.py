import asyncio
from typing import Coroutine


def async_delay(duration: int) -> asyncio.Future:
    loop = asyncio.get_event_loop()
    fut = asyncio.Future()
    loop.call_later(duration, fut.set_result, None)
    return fut


def gather(*aws: Coroutine) -> asyncio.Future:

    # 你的代码
    len_aws = len(aws)
    results = [None] * len_aws
    finished = 0

    def on_done(f: asyncio.Future, idx: int) -> None:
        nonlocal finished
        results[idx] = f.result()
        finished += 1
        if finished == len_aws:
            fut.set_result(results)

    fut = asyncio.Future()
    for i, coro in enumerate(aws):
        asyncio.create_task(coro).add_done_callback(lambda f, idx=i: on_done(f, idx))
    # fut.set_result(results)
    return fut


async def coro(name: str, duration: int):
    await async_delay(duration)
    return f"{name} 完成"


async def main():
    results = await gather(
        coro("A", 2),
        coro("B", 1),
        coro("C", 3),
    )
    print(results)  # 预期: ['A 完成', 'B 完成', 'C 完成']


# asyncio.run(main())
