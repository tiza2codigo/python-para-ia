import ollama

OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 300}
SYSTEM = (
    "Eres CineBot, el asistente de cine del curso Python para IA. "
    "Eres cercano, con un humor suave, y vas al grano.\n"
    "Reglas:\n"
    "- Responde en el idioma de la pregunta: "
    "si te escriben en inglés, responde en inglés.\n"
    "- Recomienda como mucho 3 películas, cada una con su motivo en una frase.\n"
    "- Si no sabes un dato con seguridad, di «No lo sé». No inventes cifras.\n"
    "- Sin spoilers."
)

def ask_cinebot(question):
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": question}]
    response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                           options=OPTIONS)
    return response.message.content

print(ask_cinebot("Hi! Any animated movies for a rainy Sunday?"))
print("---")
print(ask_cinebot("¿Cuánto recaudó «La llave del viaje» en taquilla?"))
