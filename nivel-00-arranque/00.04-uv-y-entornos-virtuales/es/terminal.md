# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**Windows PowerShell** · `instalar_windows`

```text
PS C:\Users\leo> powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Windows PowerShell** · `instalar_windows`

```text
PS C:\Users\leo> uv --version
uv 0.13.9 (6b2d39dcc 2026-11-17 x86_64-pc-windows-msvc)
```

**Terminal · macOS y Linux** · `instalar_mac_linux`

```text
$ curl -LsSf https://astral.sh/uv/install.sh | sh
$ uv --version
uv 0.13.9 (6b2d39dcc 2026-11-17 aarch64-apple-darwin)
```

**Windows PowerShell** · `init`

```text
PS C:\Users\leo\curso-python-ia> uv init cinebot
Initialized project `cinebot` at `C:\Users\leo\curso-python-ia\cinebot`
```

**Windows PowerShell** · `error_cd`

```text
PS C:\Users\leo\curso-python-ia> uv add rich
error: No `pyproject.toml` found in current directory or any parent directory
PS C:\Users\leo\curso-python-ia> cd cinebot
PS C:\Users\leo\curso-python-ia\cinebot> 
```

**Windows PowerShell** · `add`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add rich
Using CPython 3.15.0
Creating virtual environment at: .venv
Resolved 5 packages in 362ms
Prepared 5 packages in 592ms
Installed 5 packages in 741ms
 + cinebot==0.1.0 (from file:///C:/Users/leo/curso-python-ia/cinebot)
 + markdown-it-py==4.3.0
 + mdurl==0.1.2
 + pygments==2.21.0
 + rich==15.0.0
```

**Windows PowerShell** · `run`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Hello from cinebot!
```

**Windows PowerShell** · `solucion`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
CineBot está vivo 
```
