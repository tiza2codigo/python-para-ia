import ollama
import pandas as pd

movies = pd.read_csv("data/movies.csv")
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 300}

def search_catalog(genre: str, min_rating: float) -> str:
    """Search the catalog for movies by genre and minimum rating.

    Args:
      genre: one of: Drama, Comedy, Action, Thriller, Horror,
        Romance, Sci-Fi, Adventure, Animation or Documentary
      min_rating: the minimum rating, from 0 to 10
    """
    hits = movies[(movies["genre"] == genre) & (movies["rating"] >= min_rating)]
    best = hits.nlargest(5, "rating")
    best = best[["title", "year", "rating"]]
    return best.to_json(orient="records", force_ascii=False)

def get_movie(title: str) -> str:
    """Get a movie's details: director, running time, year, genre and rating.

    Args:
      title: the exact movie title
    """
    row = movies[movies["title"] == title].iloc[0]
    columns = ["title", "year", "genre", "director", "duration_min", "rating"]
    return row[columns].to_json(force_ascii=False)

TOOLS = {"search_catalog": search_catalog, "get_movie": get_movie}

question = ("Two things: who directed Teo's Dream and how long is it? "
            "And which animated movies are rated 9 or higher?")
messages = [{"role": "user", "content": question}]
response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                       tools=list(TOOLS.values()), options=OPTIONS)
messages.append(response.message)

for call in response.message.tool_calls:
    print("Asks for:", call.function.name, call.function.arguments)
    function = TOOLS[call.function.name]
    result = function(**call.function.arguments)
    messages.append({"role": "tool", "content": result,
                     "tool_name": call.function.name})

response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                       options=OPTIONS)
print(response.message.content)
