# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python stream_chat.py
La película que vees hoy con tu abuela es "La Llorona", una historia de
misterio y tristeza. ¡Es una película muy emocionante y recomendada!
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
PS C:\Users\leo> ollama run qwen3:1.7b --think=false "Recomiéndame una película de ciencia ficción en una frase."
"La Llama de la Oscuridad" – una película de ciencia ficción que mezcla terror, acción y reflexión sobre la naturaleza de la
verdad.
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
La película que vees hoy con tu abuela es "La Llorona", una historia de
misterio y tristeza. ¡Es una película muy emocionante y recomendada!
```

**terminal** · `demo_uso`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python chat.py
La película que vees hoy con tu abuela es "La Llorona", una historia de
misterio y tristeza. ¡Es una película muy emocionante y recomendada!
---
tokens de entrada: 45
tokens de salida:  41
tiempo: 0.2 s
```

**terminal** · `demo_trozos`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python stream_chat.py
La película que vees hoy con tu abuela es "La Llorona", una historia de
misterio y tristeza. ¡Es una película muy emocionante y recomendada!
```

**terminal** · `demo_trozos`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python stream_chat.py
La| película| que| ve|es| hoy| con| tu| ab|uela| es| "|La| L|lor|ona|",|
una| historia| de| m|ister|io| y| tr|iste|za|.| ¡|Es| una| película| muy|
emoc|ion|ante| y| recomend|ada|!||
```

**terminal** · `demo_env`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python config.py
Clave cargada: 14 caracteres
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
[24.8 s] James Cameron dirigió *Regreso al futuro*.
[0.2 s] 1. La Sombra del Viento
2. El Rey León
3. La Diosa de los Cielos
```
