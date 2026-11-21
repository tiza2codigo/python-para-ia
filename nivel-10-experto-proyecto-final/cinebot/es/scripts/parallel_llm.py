import asyncio
import time

import ollama

QUESTIONS = ["Resume en una frase: un detective retirado recibe una carta.",
             "Di en una frase por qué gusta la ciencia ficción."]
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


asyncio.run(one_by_one())  # calienta: carga el modelo
for name, run in [("una detrás de otra", one_by_one), ("a la vez", together)]:
    start = time.perf_counter()
    asyncio.run(run())
    print(f"{name + ':':<20}{time.perf_counter() - start:.2f} s")
