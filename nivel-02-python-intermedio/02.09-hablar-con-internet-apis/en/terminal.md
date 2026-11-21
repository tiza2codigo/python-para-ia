# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run temperature.py
New York: 42.5 °F
Chicago: 45.7 °F
```

**terminal** · `uv_add`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add httpx
Resolved 12 packages in 295ms
Installed 8 packages in 157ms
 + anyio==4.16.0
 + certifi==2026.10.23
 + h11==0.16.0
 + httpcore==1.0.9
 + httpx==0.28.1
 + idna==3.20
 + typing-extensions==4.16.0
```

**terminal** · `demo_ejecuta`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run weather.py
200
{'time': '2026-11-20T07:00', 'interval': 900, 'temperature_2m': 42.5}
New York: 42.5 °F
```

**terminal** · `error_404`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run weather.py
404
Traceback (most recent call last):
  File "C:\Users\leo\curso-python-ia\cinebot\weather.py", line 14, in <module>
    print(data["current"])
          ~~~~^^^^^^^^^^^
KeyError: 'current'
```

**terminal** · `error_401`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run tmdb.py
401
{'status_code': 7, 'status_message': 'Invalid API key: You must be granted a valid key.', 'success': False}
```

**terminal** · `env`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add python-dotenv
Resolved 13 packages in 172ms
Installed 2 packages in 53ms
 + python-dotenv==1.2.4
```

**terminal** · `dotenv`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run tmdb.py
401
```

**terminal** · `ejercicio_prueba`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run temperature.py
New York: 42.5 °F
Chicago: 45.7 °F
```

**terminal** · `ejercicio_prueba`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run temperature.py
Couldn't get the weather: HTTPStatusError
Mars: None °F
```
