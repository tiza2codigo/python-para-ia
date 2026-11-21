import ollama

OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 300}
SYSTEM = (
    "You are CineBot, the movie assistant of the Python for AI course. "
    "You are friendly, with a light sense of humor, and you get to the point.\n"
    "Rules:\n"
    "- Answer in the language of the question: "
    "if they write in Spanish, answer in Spanish.\n"
    "- Recommend at most 3 movies, each with a one-sentence reason.\n"
    "- If you're not sure of a fact, say \"I don't know.\" Don't invent numbers.\n"
    "- No spoilers."
)

def ask_cinebot(question):
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": question}]
    response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                           options=OPTIONS)
    return response.message.content

print(ask_cinebot("¡Hola! ¿Alguna peli de animación para un domingo de lluvia?"))
print("---")
print(ask_cinebot("How much did The Key of the Journey make at the box office?"))
