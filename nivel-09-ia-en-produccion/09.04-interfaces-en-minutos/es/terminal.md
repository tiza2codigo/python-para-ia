# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `instalar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add streamlit gradio httpx
Resolved 151 packages in 218ms
Installed 18 packages in 1.41s
 + gradio==6.32.0
 + streamlit==1.67.0
```

**terminal** · `instalar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run uvicorn cinebot.api:app
INFO:     Started server process [22884]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

**terminal** · `ejecutar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run streamlit run app.py
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
```

**terminal** · `ejecutar`

```text
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     127.0.0.1:52915 - "GET /titles HTTP/1.1" 200 OK
```

**terminal** · `gradio_error`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python gradio_app.py
* Running on local URL:  http://127.0.0.1:7860
* To create a public link, set `share=True` in `launch()`.
Traceback (most recent call last):
    raise KeyError(title)
KeyError: 'el tren y la niebla'
```

**terminal** · `gradio_bien`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python gradio_app.py
* Running on local URL:  http://127.0.0.1:7860
* To create a public link, set `share=True` in `launch()`.
Traceback (most recent call last):
    raise KeyError(title)
KeyError: 'el tren y la niebla'
```
