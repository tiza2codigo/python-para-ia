import ollama
import pandas as pd

movies = pd.read_csv("data/movies.csv")
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 300}

def search_catalog(genre: str, min_rating: float) -> str:
    """Busca películas del catálogo por género y nota mínima.

    Args:
      genre: uno de estos: Drama, Comedia, Acción, Thriller, Terror,
        Romance, Ciencia ficción, Aventura, Animación o Documental
      min_rating: la nota mínima, de 0 a 10
    """
    hits = movies[(movies["genre"] == genre) & (movies["rating"] >= min_rating)]
    best = hits.nlargest(5, "rating")
    best = best[["title", "year", "rating"]]
    return best.to_json(orient="records", force_ascii=False)

def get_movie(title: str) -> str:
    """Da la ficha de una película: director, duración, año, género y nota.

    Args:
      title: el título exacto de la película
    """
    row = movies[movies["title"] == title].iloc[0]
    columns = ["title", "year", "genre", "director", "duration_min", "rating"]
    return row[columns].to_json(force_ascii=False)

TOOLS = {"search_catalog": search_catalog, "get_movie": get_movie}

question = ("Dos cosas: ¿quién dirige «El sueño de Teo» y cuánto dura? "
            "¿Y qué películas de animación tienen un 9 o más?")
messages = [{"role": "user", "content": question}]
response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                       tools=list(TOOLS.values()), options=OPTIONS)
messages.append(response.message)

for call in response.message.tool_calls:
    print("Pide:", call.function.name, call.function.arguments)
    function = TOOLS[call.function.name]
    result = function(**call.function.arguments)
    messages.append({"role": "tool", "content": result,
                     "tool_name": call.function.name})

response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                       options=OPTIONS)
print(response.message.content)
