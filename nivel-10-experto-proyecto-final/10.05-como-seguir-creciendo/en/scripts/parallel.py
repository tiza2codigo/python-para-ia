import asyncio
import time

from cinebot.tools import run_tool

TITLES = ["Teo's Dream", "The Lighthouse of the Desert",
          "The River of the Echo", "Dario and the Promise",
          "The Shadow of the Bridge", "Nights in Iceland"]


def calls(title):
    return [("get_movie", {"title": title}),
            ("reviews_summary", {"title": title})]


def one_by_one(tool_calls):
    return [run_tool(name, args) for name, args in tool_calls]


async def together(tool_calls):
    jobs = [asyncio.to_thread(run_tool, name, args)
            for name, args in tool_calls]
    return await asyncio.gather(*jobs)


one_by_one(calls("The Signal of the Shadow"))  # warm-up
# new titles for every measurement: no cache
for one, other in zip(TITLES[::2], TITLES[1::2]):
    start = time.perf_counter()
    one_by_one(calls(one))
    middle = time.perf_counter()
    asyncio.run(together(calls(other)))
    end = time.perf_counter()
    print(f"one after another:  {(middle - start) * 1000:.1f} ms")
    print(f"at the same time:   {(end - middle) * 1000:.1f} ms")
