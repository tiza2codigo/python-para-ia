import ollama
from tools import TOOLS

MODEL = "qwen3:1.7b"
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 300}
SYSTEM = ("You are CineBot, an agent with tools. Never make up data "
          "or ask questions. Use whatever tools you need and, "
          "at the end, recommend one movie in two sentences.")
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
            print(f"Step {step}: {name}({args})")
            try:
                result = tools[name](**args)
            except Exception as error:
                result = f"Error: {error}"
            print("   →", result)
            messages.append({"role": "tool", "tool_name": name,
                             "content": result})
    messages.append({"role": "user", "content": "You're out of steps. "
                     "Explain in two sentences how far you got and "
                     "what's left."})
    reply = ollama.chat(model=MODEL, messages=messages, think=False,
                        options=OPTIONS)
    print("CineBot, unfinished:", reply.message.content)
    return messages

if __name__ == "__main__":
    task = ("Find the best movie in each genre: drama, comedy, action, "
            "horror, sci-fi and animation. Then check their reviews and "
            "recommend one.")
    messages = run_agent(task, TOOLS)
    print(len(messages), "messages in memory")
