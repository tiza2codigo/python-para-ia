# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `demo_list`

```text
PS C:\Users\leo\curso-python-ia\cinebot> ollama list
NAME           ID              SIZE      MODIFIED
qwen3:1.7b     8f68893c685c    1.4 GB    39 minutes ago
gemma3:1b      97558784bdc9    806 MB    46 minutes ago
llama3.2:3b    a80c4f17acd5    2.0 GB    46 minutes ago
```

**terminal** · `demo_list`

```text
PS C:\Users\leo\curso-python-ia\cinebot> ollama show llama3.2:3b
  Model
    architecture        llama
    parameters          3.2B
    context length      131072
    quantization        Q4_K_M

  Capabilities
    completion
    tools

  License
    LLAMA 3.2 COMMUNITY LICENSE AGREEMENT
    Llama 3.2 Version Release Date: September 25, 2024
```

**terminal** · `demo_terminal`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python compare.py
gemma3:1b    0.8 GB  222 tokens/s
   ¡Claro! Si quieres reírte y tienes solo dos horas, te recomiendo **El tren y la niebla** por su humor y la atmósfera que
crea.  ¡Es una comedia que te hará reír a carcajadas!
qwen3:1.7b   1.4 GB  294 tokens/s
   Si quieres reírte, **El tren y la niebla** es ideal porque es cómica y breve, mientras que **El verano del fuego** es más
terror y largo. Por lo tanto, **El tren y la niebla** es la opción más adecuada para un rato de risa en dos horas.
llama3.2:3b  2.0 GB  221 tokens/s
   Para reírte en solo dos horas, te recomiendo "La promesa y la memoria" (comedia, 110 min), ya que es la opción más corta y
seguramente te brindará el humor que buscas.
```

**terminal** · `demo_ps`

```text
PS C:\Users\leo\curso-python-ia\cinebot> ollama ps
NAME           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL
llama3.2:3b    a80c4f17acd5    2.6 GB    100% GPU     4096       llamacpp    4 minutes from now
gemma3:1b      97558784bdc9    879 MB    100% GPU     4096       llamacpp    4 minutes from now
qwen3:1.7b     8f68893c685c    1.7 GB    100% GPU     4096       llamacpp    4 minutes from now
```

**terminal** · `ejercicio_codigo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python memory.py
         16 bits     8 bits     4 bits
   1B     2.4 GB     1.2 GB     0.6 GB
   3B     7.2 GB     3.6 GB     1.8 GB
   8B    19.2 GB     9.6 GB     4.8 GB
  14B    33.6 GB    16.8 GB     8.4 GB
  70B   168.0 GB    84.0 GB    42.0 GB
```

**terminal** · `ejercicio_resultado`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python memory.py
         16 bits     8 bits     4 bits
   1B     2.4 GB     1.2 GB     0.6 GB
   3B     7.2 GB     3.6 GB     1.8 GB
   8B    19.2 GB     9.6 GB     4.8 GB
  14B    33.6 GB    16.8 GB     8.4 GB
  70B   168.0 GB    84.0 GB    42.0 GB
```
