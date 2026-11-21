# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> ls -n
.pytest_cache
.venv
data
index
models
src
tests
.python-version
classify.py
index.py
movies.json
people.py
pyproject.toml
README.md
report.ipynb
traps.py
try_bot.py
try_nlp.py
uv.lock
```

**terminal** · `ordenar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> mkdir notebooks, scripts, evals
PS C:\Users\leo\curso-python-ia\cinebot> mv report.ipynb, people.py, traps.py, try_*.py noteb
ooks
PS C:\Users\leo\curso-python-ia\cinebot> mv classify.py, index.py scripts
PS C:\Users\leo\curso-python-ia\cinebot> mv movies.json data
PS C:\Users\leo\curso-python-ia\cinebot> mv tests\test_assistant.py evals\test_cinebot.py
PS C:\Users\leo\curso-python-ia\cinebot> ls -n
.pytest_cache
.venv
data
evals
index
models
notebooks
scripts
src
tests
.gitignore
.python-version
pyproject.toml
README.md
uv.lock
```

**terminal** · `config_codigo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add pydantic-settings
Resolved 131 packages in 205ms
Installed 1 package in 18ms
```

**terminal** · `prueba_config`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python -c "from cinebot.config import setting
s; print(settings)"
data_dir=WindowsPath('C:/Users/leo/curso-python-ia/cinebot/data') model_path=WindowsPath('C:/
Users/leo/curso-python-ia/cinebot/models') ollama_model='llama3.2:3b' max_messages=6
PS C:\Users\leo\curso-python-ia\cinebot> uv run python -c "from cinebot.config import setting
s; print(settings)"
data_dir=WindowsPath('C:/Users/leo/curso-python-ia/cinebot/data') model_path=WindowsPath('C:/
Users/leo/curso-python-ia/cinebot/models') ollama_model='qwen3:1.7b' max_messages=4
PS C:\Users\leo\curso-python-ia\cinebot> $env:CINEBOT_MAX_MESSAGES = "10"
PS C:\Users\leo\curso-python-ia\cinebot> uv run python -c "from cinebot.config import setting
s; print(settings)"
data_dir=WindowsPath('C:/Users/leo/curso-python-ia/cinebot/data') model_path=WindowsPath('C:/
Users/leo/curso-python-ia/cinebot/models') ollama_model='qwen3:1.7b' max_messages=10
```

**terminal** · `chat_ruido`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
02:48:15 INFO cinebot.assistant: model llama3.2:3b, memory of 6 messages
CineBot: Hi! What do you feel like watching? (quit to finish)
You: What do people think of The Codex in the Fog?
02:48:20 INFO httpx2: HTTP Request: GET https://huggingface.co/api/models/sentence-transforme
rs/paraphrase-multilingual-MiniLM-L12-v2 "HTTP/1.1 200 OK"
02:48:20 INFO sentence_transformers.base.model: Loading SentenceTransformer model from senten
ce-transformers/paraphrase-multilingual-MiniLM-L12-v2.
02:48:21 INFO httpx2: HTTP Request: GET https://huggingface.co/api/models/sentence-transforme
rs/paraphrase-multilingual-MiniLM-L12-v2/tree/main/additional_chat_templates?recursive=false&
expand=false "HTTP/1.1 404 Not Found"
02:48:21 INFO httpx2: HTTP Request: GET https://huggingface.co/api/models/sentence-transforme
rs/paraphrase-multilingual-MiniLM-L12-v2/tree/main?recursive=true&expand=false "HTTP/1.1 200 
OK"
02:48:23 INFO httpx2: HTTP Request: GET https://huggingface.co/api/models/sentence-transforme
rs/paraphrase-multilingual-MiniLM-L12-v2 "HTTP/1.1 200 OK"
02:48:24 INFO httpx: HTTP Request: POST http://127.0.0.1:11434/api/chat "HTTP/1.1 200 OK"
02:48:24 INFO cinebot.assistant: tool reviews_summary({'title': 'The Codex in the Fog'})
02:48:24 INFO httpx: HTTP Request: POST http://127.0.0.1:11434/api/chat "HTTP/1.1 200 OK"
CineBot: People generally think highly of "The Codex in the Fog", with many praising its enga
ging pacing, impressive cinematography, and strong script.
You: quit
```

**terminal** · `copia`

```text
PS C:\Users\leo\copia\cinebot> ls -n
data
evals
index
models
notebooks
scripts
src
tests
.gitignore
.python-version
pyproject.toml
README.md
uv.lock
PS C:\Users\leo\copia\cinebot> uv sync
Creating virtual environment at: .venv
Resolved 131 packages in 1ms
Installed 110 packages in 17.39s
 + pandas==3.1.1
 + pydantic-settings==2.16.3
 + torch==2.15.0
```

**terminal** · `copia_pytest`

```text
PS C:\Users\leo\copia\cinebot> uv run pytest
collected 21 items

tests\test_assistant.py ..                               [  9%]
tests\test_collection.py .....                           [ 33%]
tests\test_ml.py ....                                    [ 52%]
tests\test_movie.py ....                                 [ 71%]
tests\test_nlp.py ..                                     [ 80%]
tests\test_storage.py ...                                [ 95%]
tests\test_vision.py .                                   [100%]

===================== 21 passed in 28.88s =====================
```

**terminal** · `ejercicio_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
02:49:56 INFO cinebot.assistant: model llama3.2:3b, memory of 6 messages
CineBot: Hi! What do you feel like watching? (quit to finish)
You: How do I make pancakes?
02:50:04 INFO cinebot.assistant: question 'How do I make pancakes?' in 7.9 s
CineBot: I only talk about movies.
You: Recommend me something similar to The Codex in the Fog.
02:50:05 INFO cinebot.assistant: tool similar_to({'title': 'The Codex in the Fog'})
02:50:05 INFO cinebot.assistant: question 'Recommend me something similar to The Codex in the
 Fog.' in 0.7 s
CineBot: If you liked "The Codex in the Fog", you might also enjoy "The Secret of the Trace",
 "The Song and the Bridge", or "The Key and the Mirror".
You: quit
```
