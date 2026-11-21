# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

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
Resolved 131 packages in 203ms
Installed 1 package in 15ms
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
02:43:44 INFO cinebot.assistant: modelo llama3.2:3b, memoria de 6 mensajes
CineBot: ¡Hola! ¿Qué te apetece ver? (salir para terminar)
Tú: ¿Qué opina la gente de El sueño de Teo?
02:43:49 INFO httpx2: HTTP Request: GET https://huggingface.co/api/models/sentence-transforme
rs/paraphrase-multilingual-MiniLM-L12-v2 "HTTP/1.1 200 OK"
02:43:49 INFO sentence_transformers.base.model: Loading SentenceTransformer model from senten
ce-transformers/paraphrase-multilingual-MiniLM-L12-v2.
02:43:50 INFO httpx2: HTTP Request: GET https://huggingface.co/api/models/sentence-transforme
rs/paraphrase-multilingual-MiniLM-L12-v2/tree/main/additional_chat_templates?recursive=false&
expand=false "HTTP/1.1 404 Not Found"
02:43:50 INFO httpx2: HTTP Request: GET https://huggingface.co/api/models/sentence-transforme
rs/paraphrase-multilingual-MiniLM-L12-v2/tree/main?recursive=true&expand=false "HTTP/1.1 200 
OK"
02:43:51 INFO httpx2: HTTP Request: GET https://huggingface.co/api/models/sentence-transforme
rs/paraphrase-multilingual-MiniLM-L12-v2 "HTTP/1.1 200 OK"
02:43:55 INFO httpx: HTTP Request: POST http://127.0.0.1:11434/api/chat "HTTP/1.1 200 OK"
02:43:55 INFO cinebot.assistant: herramienta reviews_summary({'title': 'El sueño de Teo'})
02:43:55 INFO httpx: HTTP Request: POST http://127.0.0.1:11434/api/chat "HTTP/1.1 200 OK"
CineBot: No lo sé.
Tú: salir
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
Installed 110 packages in 11.09s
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

===================== 21 passed in 30.70s =====================
```

**terminal** · `ejercicio_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
02:45:21 INFO cinebot.assistant: modelo llama3.2:3b, memoria de 6 mensajes
CineBot: ¡Hola! ¿Qué te apetece ver? (salir para terminar)
Tú: ¿Cómo se hace una tortilla de patatas?
02:45:29 INFO cinebot.assistant: pregunta '¿Cómo se hace una tortilla de patatas?' en 7.9 s
CineBot: Solo hablo de cine.
Tú: ¿Me recomiendas alguna parecida a El sueño de Teo?
02:45:29 INFO cinebot.assistant: herramienta similar_to({'title': 'El sueño de Teo'})
02:45:30 INFO cinebot.assistant: pregunta '¿Me recomiendas alguna parecida a El sueño de Teo?
' en 0.5 s
CineBot: ¿Cuál de estos títulos tiene su ficha?
Tú: salir
```
