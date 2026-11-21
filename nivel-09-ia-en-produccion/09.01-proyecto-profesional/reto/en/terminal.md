# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `reto91_debug`

```text
PS C:\Users\leo\curso-python-ia\cinebot> $env:CINEBOT_LOG_LEVEL = "DEBUG"
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
03:00:04 INFO cinebot.assistant: model llama3.2:3b, memory of 6 messages
CineBot: Hi! What do you feel like watching? (quit to finish)
You: Can you recommend a comedy?
03:00:04 DEBUG chromadb.config: Starting component System
03:00:09 DEBUG httpcore2.connection: connect_tcp.started host='huggingface.co' port=443 …
  …
03:00:12 DEBUG cinebot.assistant: sources: The Golden House · The Broken Summer · …
03:00:12 DEBUG httpcore.http11: send_request_headers.started request=<Request [b'POST']>
03:00:12 INFO cinebot.assistant: tool search_catalog({'genre': 'Comedy', 'min_rating': 7.1})
  …
03:00:12 INFO cinebot.assistant: question 'Can you recommend a comedy?' in 8.0 s
CineBot: I don't know.
```

**terminal** · `reto91_warning`

```text
PS C:\Users\leo\curso-python-ia\cinebot> $env:CINEBOT_LOG_LEVEL = "WARNING"
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
CineBot: Hi! What do you feel like watching? (quit to finish)
You: Can you recommend a comedy?
CineBot: I don't know.
You: quit
```
