# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `demo_arbol`

```text
PS ...\cinebot> tree /A
C:.
+---.github
|   \---workflows
+---data
|   \---posters
|       +---comedy
|       +---horror
|       +---romance
|       \---scifi
+---models
|   \---sentiment
+---scripts
+---src
|   \---cinebot
\---tests
```

**terminal** · `demo_arbol`

```text
PS ...\cinebot> tree /A /F src
\---cinebot
        api.py
        assistant.py
        cli.py
        config.py
        data.py
        light.py
        ml.py
        models.py
        nlp.py
        rag.py
        storage.py
        tools.py
        vision.py
        __init__.py
```

**terminal** · `demo_sync`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv sync
Creating virtual environment at: .venv
Resolved 140 packages in 1ms
Installed 37 packages in 2.12s
 + fastapi==0.165.0
 + pandas==3.1.1
 + scikit-learn==1.9.1
 + uvicorn==0.54.0
```

**terminal** · `demo_sync`

```text
PS C:\Users\leo\curso-python-ia\cinebot> $env:CINEBOT_MODE="light"; uv run uvicorn cinebot.api:app
INFO:     Started server process [3476]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
PS C:\Users\leo\curso-python-ia\cinebot> curl.exe -s localhost:8000/health
{"status":"ok","mode":"light"}
```
