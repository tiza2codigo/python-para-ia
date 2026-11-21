import ollama
import pandas as pd

movies = pd.read_csv("data/movies.csv")
GENRES = sorted(movies["genre"].unique())


def search_catalog(genre: str, min_rating: float) -> str:
    """Busca películas de un género con una nota mínima."""
    if genre not in GENRES:
        raise ValueError(f"género desconocido {genre!r}. Usa uno de {GENRES}")
    hits = movies[(movies["genre"] == genre) & (movies["rating"] >= min_rating)]
    best = hits.nlargest(3, "rating")
    return str(best[["title", "rating"]].to_dict("records"))


def get_movie(title: str) -> str:
    """Devuelve la ficha de una película por su título."""
    row = movies[movies["title"] == title].iloc[0]
    return str(row[["title", "year", "genre", "rating"]].to_dict())


TOOLS = {"search_catalog": search_catalog, "get_movie": get_movie}


def run_tool(name, args):
    if name not in TOOLS:
        return f"Error: no existe la herramienta {name}. Hay: {list(TOOLS)}"
    try:
        return TOOLS[name](**args)
    except Exception as error:
        return f"Error en {name}: {type(error).__name__}: {error}"


def ask(question):
    messages = [{"role": "user", "content": question}]
    for _ in range(4):
        response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                               tools=[search_catalog, get_movie],
                               options={"temperature": 0, "seed": 42, "num_predict": 200})
        messages.append(response.message)
        if not response.message.tool_calls:
            return response.message.content
        for call in response.message.tool_calls:
            name, args = call.function.name, call.function.arguments
            result = run_tool(name, args)
            print("  ->", name, args, "->", result)
            messages.append({"role": "tool", "content": result, "tool_name": name})
    return "No he terminado en cuatro pasos."


tests = [("get_weather", {"city": "Madrid"}),
         ("search_catalog", {"genero": "Terror"}),
         ("get_movie", {"title": "Titanic"})]
for name, args in tests:
    print(run_tool(name, args))

questions = ["Recomiéndame una película de ciencia ficción con un 8 o más.",
             "Dame la ficha de la película Titanic."]
for question in questions:
    print("\n" + question)
    print(ask(question))
