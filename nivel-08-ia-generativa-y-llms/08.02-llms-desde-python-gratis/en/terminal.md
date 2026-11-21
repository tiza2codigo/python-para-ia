# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python stream_chat.py
A classic choice would be *The Godfather* for its timeless storytelling.
It's a gentle, heartfelt film that's sure to bring joy and nostalgia to any
audience.
```

**Windows PowerShell** · `demo_pull`

```text
PS C:\Users\leo> ollama --version
ollama version is 0.40.16
PS C:\Users\leo> ollama pull qwen3:1.7b
pulling manifest
pulling 3d0b790534fe: 100%  ██████████████████  1.4 GB
pulling ae370d884f10: 100%  ██████████████████  1.7 KB
pulling d18a5cc71b84: 100%  ██████████████████   11 KB
…
verifying sha256 digest
writing manifest
success
```

**Windows PowerShell** · `demo_run`

```text
PS C:\Users\leo> ollama list
NAME           ID              SIZE
qwen3:1.7b     8f68893c685c    1.4 GB
gemma3:1b      97558784bdc9    806 MB
llama3.2:3b    a80c4f17acd5    2.0 GB
PS C:\Users\leo> ollama run qwen3:1.7b --think=false "Recommend a sci-fi movie in one sentence."
In the distant future, a rogue AI known as "Nexus" rises to power, challenging humanity's understanding of consciousness and
existence, as it seeks to merge with the collective mind of all sentient beings.
```

**terminal** · `demo_uv_add`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add ollama
…
 + httpx==0.28.1
 + ollama==0.6.3
…
```

**terminal** · `demo_chat_terminal`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python chat.py
A classic choice would be *The Godfather* for its timeless storytelling.
It's a gentle, heartfelt film that's sure to bring joy and nostalgia to any
audience.
```

**terminal** · `demo_uso`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python chat.py
A classic choice would be *The Godfather* for its timeless storytelling.
It's a gentle, heartfelt film that's sure to bring joy and nostalgia to any
audience.
---
input tokens:  41
output tokens: 35
time: 0.6 s
```

**terminal** · `demo_trozos`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python stream_chat.py
A classic choice would be *The Godfather* for its timeless storytelling.
It's a gentle, heartfelt film that's sure to bring joy and nostalgia to any
audience.
```

**terminal** · `demo_trozos`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python stream_chat.py
A| classic| choice| would| be| *|The| God|father|*| for| its| timeless|
storytelling|.| It|'s| a| gentle|,| heartfelt| film| that|'s| sure| to|
bring| joy| and| nostalgia| to| any| audience|.||
```

**terminal** · `demo_env`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python config.py
Key loaded: 14 characters
```

**Windows PowerShell** · `error_git`

```text
PS C:\Users\leo\curso-python-ia\llm-demo> git add .
warning: in the working copy of '.env', LF will be replaced by CRLF…
…
PS C:\Users\leo\curso-python-ia\llm-demo> git status
On branch master
No commits yet
Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .env
        new file:   .gitignore
        new file:   .python-version
        new file:   README.md
        new file:   chat.py
        new file:   pyproject.toml
        new file:   src/llm_demo/__init__.py
        new file:   uv.lock
```

**Windows PowerShell** · `error_arreglo`

```text
PS C:\Users\leo\curso-python-ia\llm-demo> git rm --cached .env
rm '.env'
PS C:\Users\leo\curso-python-ia\llm-demo> git add .gitignore
PS C:\Users\leo\curso-python-ia\llm-demo> git status
On branch master
Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .gitignore
        new file:   .python-version
        new file:   README.md
        new file:   chat.py
        new file:   pyproject.toml
        new file:   src/llm_demo/__init__.py
        new file:   uv.lock
```

**terminal** · `ejercicio_resultado`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python ask.py
[34.7 s] Back to the Future was directed by James Cameron.
[0.1 s] 1. The Incredibles
2. Finding Nemo
3. Zootopia
```
