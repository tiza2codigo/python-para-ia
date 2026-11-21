import asyncio
import time

from cinebot.tools import run_tool

TITLES = ["El sueño de Teo", "El faro del desierto",
          "El río del eco", "Dario y la promesa",
          "La sombra del puente", "Noches en Islandia"]


def calls(title):
    return [("get_movie", {"title": title}),
            ("reviews_summary", {"title": title})]


def one_by_one(tool_calls):
    return [run_tool(name, args) for name, args in tool_calls]


async def together(tool_calls):
    jobs = [asyncio.to_thread(run_tool, name, args)
            for name, args in tool_calls]
    return await asyncio.gather(*jobs)


one_by_one(calls("La señal de la sombra"))  # calienta
# títulos nuevos en cada medida: sin caché
for one, other in zip(TITLES[::2], TITLES[1::2]):
    start = time.perf_counter()
    one_by_one(calls(one))
    middle = time.perf_counter()
    asyncio.run(together(calls(other)))
    end = time.perf_counter()
    print(f"una detrás de otra: {(middle - start) * 1000:.1f} ms")
    print(f"a la vez:           {(end - middle) * 1000:.1f} ms")
