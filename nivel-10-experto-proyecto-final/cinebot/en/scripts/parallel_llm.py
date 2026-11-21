import asyncio
import time

import ollama

QUESTIONS = ["Sum up in one sentence: a retired detective gets a letter.",
             "Say in one sentence why people love sci-fi."]
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 120}


async def ask(client, question):
    messages = [{"role": "user", "content": question}]
    response = await client.chat("llama3.2:3b", messages, options=OPTIONS)
    return response.message.content


async def one_by_one():
    client = ollama.AsyncClient()
    return [await ask(client, q) for q in QUESTIONS]


async def together():
    client = ollama.AsyncClient()
    return await asyncio.gather(*[ask(client, q) for q in QUESTIONS])


asyncio.run(one_by_one())  # warm-up: loads the model
for name, run in [("one after another", one_by_one), ("at the same time", together)]:
    start = time.perf_counter()
    asyncio.run(run())
    print(f"{name + ':':<20}{time.perf_counter() - start:.2f} s")
