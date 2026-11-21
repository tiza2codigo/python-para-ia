import asyncio
import time


async def slow_tool(seconds):
    await asyncio.sleep(seconds)


async def main():
    start = time.perf_counter()
    await slow_tool(1)
    await slow_tool(1)
    print(f"Una detrás de otra: {time.perf_counter() - start:.2f} s")
    start = time.perf_counter()
    await asyncio.gather(slow_tool(1), slow_tool(1))
    print(f"A la vez: {time.perf_counter() - start:.2f} s")


asyncio.run(main())
