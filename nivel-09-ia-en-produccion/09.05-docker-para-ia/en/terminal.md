# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `uv_add`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add fastapi uvicorn pydantic-settings
Resolved 133 packages in 255ms
Installed 27 packages in 1.57s
 + fastapi==0.165.0
 + pydantic-settings==2.16.3
 + uvicorn==0.54.0
PS C:\Users\leo\curso-python-ia\cinebot> uv add --group web streamlit httpx
Installed 31 packages in 785ms
 + httpx==0.28.1
 + streamlit==1.67.0
```

**terminal** · `build`

```text
PS C:\Users\leo\curso-python-ia\cinebot> docker build --progress=plain -t cinebot-api .
#8 [stage-0 2/9] COPY --from=ghcr.io/astral-sh/uv:0.13.9 /uv /bin/uv
#11 [stage-0 5/9] RUN uv sync --locked --no-dev --no-install-project
#11 0.490 Creating virtual environment at: .venv
#11 8.947 Prepared 26 packages in 8.43s
#11 9.176 Installed 26 packages in 230ms
#11 DONE 9.7s
#12 [stage-0 6/9] COPY src ./src
#15 [stage-0 9/9] RUN uv sync --locked --no-dev
#16 naming to docker.io/library/cinebot-api:latest done
```

**terminal** · `cache`

```text
PS C:\Users\leo\curso-python-ia\cinebot> docker build --progress=plain -t cinebot-api .
#9 [stage-0 4/9] COPY pyproject.toml uv.lock ./
#9 CACHED
#11 [stage-0 5/9] RUN uv sync --locked --no-dev --no-install-project
#11 CACHED
#12 [stage-0 6/9] COPY src ./src
#12 DONE 0.5s
#15 [stage-0 9/9] RUN uv sync --locked --no-dev
#15 DONE 0.6s
```

**terminal** · `run`

```text
PS C:\Users\leo\curso-python-ia\cinebot> docker run -p 8000:8000 cinebot-api
INFO:     Started server process [1]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**terminal** · `run`

```text
PS C:\Users\leo\curso-python-ia\cinebot> curl.exe -s localhost:8000/health
{"status":"ok","mode":"light"}
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
{'status': 'ok', 'mode': 'light'}
{'movie_id': 1, 'title': 'The Signal of the Shadow', 'year': 1996, 'genre': 'Drama', 'rating': 7.4}
The Secret of the Trace 7.9
The Song and the Bridge 8.1
The Key and the Mirror 8.2
The best horror movies: "The Summer of the Fire", "The Dream of the Maze", "Bruno's Dream"
I only know titles and genres. Try: the best horror movies.
```

**terminal** · `sin_host`

```text
PS C:\Users\leo\curso-python-ia\cinebot> docker run -p 8000:8000 cinebot-api uvicorn cinebot.api:app
INFO:     Started server process [1]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

**terminal** · `sin_host`

```text
PS C:\Users\leo\curso-python-ia\cinebot> curl.exe -s -S localhost:8000/health
curl: (52) Empty reply from server
```

**terminal** · `compose_up`

```text
PS C:\Users\leo\curso-python-ia\cinebot> docker compose up --build -d
Image cinebot-api Built
Image cinebot-web Built
Network cinebot_default Created
Container cinebot-api-1 Created
Container cinebot-web-1 Created
Container cinebot-api-1 Started
Container cinebot-web-1 Started
PS C:\Users\leo\curso-python-ia\cinebot> docker compose logs
api-1  | INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
web-1  |   Local URL: http://localhost:8501
```

**terminal** · `web`

```text
api-1  | INFO:     172.18.0.3:40174 - "GET /titles HTTP/1.1" 200 OK
api-1  | INFO:     172.18.0.3:34744 - "POST /ask HTTP/1.1" 200 OK
api-1  | INFO:     172.18.0.3:34750 - "POST /ask HTTP/1.1" 200 OK
```

**terminal** · `tamano_1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> docker images cinebot-api
IMAGE                ID             DISK USAGE   CONTENT SIZE   EXTRA
cinebot-api:latest   16485ed3029e        595MB          139MB        
```

**terminal** · `tamano_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> docker build --progress=plain -f Dockerfile.big -t cinebot-api:big .
#5 transferring context: 1.08GB 114.1s done
#10 [stage-0 4/5] COPY . .
#11 1.859 Removed virtual environment at: .venv
#11 1.859 Creating virtual environment at: .venv
```

**terminal** · `tamano_2`

```text
IMAGE                ID             DISK USAGE   CONTENT SIZE   EXTRA
cinebot-api:big      e7d33468723a       3.83GB         1.21GB        
```

**terminal** · `tamano_4`

```text
PS C:\Users\leo\curso-python-ia\cinebot> docker images cinebot-api
IMAGE                ID             DISK USAGE   CONTENT SIZE   EXTRA
cinebot-api:big      e7d33468723a       3.83GB         1.21GB        
cinebot-api:latest   16485ed3029e        595MB          139MB        
cinebot-api:multi    0c4e707fcc55        529MB          120MB        
```
