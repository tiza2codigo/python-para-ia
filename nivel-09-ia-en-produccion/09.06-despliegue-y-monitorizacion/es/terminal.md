# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `app_recs`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check
All checks passed!
```

**terminal** · `push`

```text
PS C:\Users\leo\curso-python-ia\cinebot> git init -b main
PS C:\Users\leo\curso-python-ia\cinebot> git add .
PS C:\Users\leo\curso-python-ia\cinebot> git commit -m "CineBot en Streamlit Cloud"
PS C:\Users\leo\curso-python-ia\cinebot> git remote add origin https://github.com/tiza2codigo/cinebot.git
PS C:\Users\leo\curso-python-ia\cinebot> git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/tiza2codigo/cinebot.git
 * [new branch]      main -> main
```

**Manage app** · `logs_deploy`

```text
[10:50:23] Starting up repository: 'cinebot', branch: 'main', main module: 'streamlit_app.py'
[10:50:25] Cloned repository!
[10:50:26] Processing dependencies...
Installed 36 packages in 121ms
 + cinebot==0.1.0 (from file:///mount/src/cinebot)
[10:50:31] Python dependencies were installed from /mount/src/cinebot/uv.lock using uv-sync.
Check if streamlit is installed
Using uv pip install.
 + streamlit==1.67.0
[10:50:35] Processed dependencies!
2026-11-21 10:50:38.220 Uvicorn server started on :::8501
```

**Manage app** · `app_publica`

```text
2026-11-21 10:51:25,884 INFO chat: 12 ms
2026-11-21 10:51:28,943 INFO chat: 41 ms
2026-11-21 10:51:45,306 INFO recomendar: El sueño de Teo -> 5 películas
```

**terminal** · `ejercicio_push`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv version --bump minor
cinebot 0.1.0 => 0.2.0
PS C:\Users\leo\curso-python-ia\cinebot> git commit -am "Pie con versión y tiempo en marcha"
PS C:\Users\leo\curso-python-ia\cinebot> git push
To https://github.com/tiza2codigo/cinebot.git
   8f49d1d..5a7360e  main -> main
```

**Manage app** · `ejercicio_error`

```text
[10:53:05] Processing dependencies...
Uninstalled 21 packages in 65ms
 - streamlit==1.67.0
[10:53:08] Processed dependencies!
sudo: /home/adminuser/venv/bin/streamlit: command not found
[10:53:11] error restarting streamlit: exit status 7: output: streamlit: stopped
streamlit: ERROR (spawn error)
```

**terminal** · `ejercicio_arreglo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv lock
PS C:\Users\leo\curso-python-ia\cinebot> git commit -am "Streamlit en los grupos por defecto de uv"
PS C:\Users\leo\curso-python-ia\cinebot> git push
To https://github.com/tiza2codigo/cinebot.git
   5a7360e..2f1476c  main -> main
```

**Manage app** · `ejercicio_resultado`

```text
Installed 21 packages in 32ms
 + streamlit==1.67.0
[10:54:50] Processed dependencies!
2026-11-21 10:54:52.668 Uvicorn server started on :::8501
[10:54:54] Updated app!
2026-11-21 10:55:03,402 INFO CineBot 0.2.0 arrancado
```
