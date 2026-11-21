import ollama
from tools import TOOLS

MODEL = "qwen3:1.7b"
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 300}
SYSTEM = ("Eres CineBot, un agente con herramientas. Nunca inventes datos "
          "ni hagas preguntas. Usa las herramientas que hagan falta y, "
          "al final, recomienda una película en dos frases.")
MAX_STEPS = 5

def run_agent(task, tools):
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": task}]
    step = 0
    while step < MAX_STEPS:
        reply = ollama.chat(model=MODEL, messages=messages, think=False,
                            tools=list(tools.values()), options=OPTIONS)
        messages.append(reply.message)
        if not reply.message.tool_calls:
            print("CineBot:", reply.message.content)
            return messages
        for call in reply.message.tool_calls:
            if step == MAX_STEPS:
                break
            step += 1
            name, args = call.function.name, call.function.arguments
            print(f"Paso {step}: {name}({args})")
            try:
                result = tools[name](**args)
            except Exception as error:
                result = f"Error: {error}"
            print("   →", result)
            messages.append({"role": "tool", "tool_name": name,
                             "content": result})
    messages.append({"role": "user", "content": "Se acabaron los pasos. "
                     "Explica en dos frases hasta dónde has llegado y "
                     "qué te falta."})
    reply = ollama.chat(model=MODEL, messages=messages, think=False,
                        options=OPTIONS)
    print("CineBot, sin terminar:", reply.message.content)
    return messages

if __name__ == "__main__":
    task = ("Busca la mejor película de cada género: drama, comedia, "
            "acción, terror, ciencia ficción y animación. Luego mira sus "
            "reseñas y recomiéndame una.")
    messages = run_agent(task, TOOLS)
    print(len(messages), "mensajes en la memoria")
