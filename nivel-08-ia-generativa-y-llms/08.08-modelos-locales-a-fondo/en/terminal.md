# In the terminal

The commands and real outputs shown in the video, in order.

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
gemma3:1b    0.8 GB  135 tokens/s
   Based on your preference for laughter and a two-hour time commitment, I’d recommend **The Train and the Fog** – it’s a comedy
with a great sense of humor and a runtime that fits your preference.
qwen3:1.7b   1.4 GB  34 tokens/s
   I recommend The Train and the Fog for its comedic timing, as it's shorter and more suitable for a two-hour laugh session.
llama3.2:3b  2.0 GB  172 tokens/s
   I'd recommend "The Promise and the Memory" as it's a comedy and has a shorter runtime of 110 minutes, allowing you to enjoy a
good laugh within your 2-hour time frame.
```

**terminal** · `demo_ps`

```text
PS C:\Users\leo\curso-python-ia\cinebot> ollama ps
NAME           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL
llama3.2:3b    a80c4f17acd5    2.6 GB    100% GPU     4096       llamacpp    4 minutes from now
qwen3:1.7b     8f68893c685c    1.9 GB    100% CPU     4096       llamacpp    4 minutes from now
gemma3:1b      97558784bdc9    879 MB    100% GPU     4096       llamacpp    4 minutes from now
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
