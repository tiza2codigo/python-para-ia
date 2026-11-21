# 2.2 · Errores bajo control / Handling Errors

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.2 · Errores bajo control**

### Qué aprenderás

1. Capturar errores con try y except
2. else y finally
3. Lanzar tus propios errores con raise

### Chuleta

- Una excepción es una alarma: except la atiende, y si nadie lo hace, el programa se para
- Captura solo lo que esperas: except ValueError, nunca un except vacío
- else si todo fue bien, finally siempre; raise lanza tu propia alarma

### Archivos

- [`es/ask_rating.py`](es/ask_rating.py)
- [`es/average.py`](es/average.py)
- [`es/average_error_en_directo.py`](es/average_error_en_directo.py)
- [`es/bare.py`](es/bare.py)
- [`es/check.py`](es/check.py)
- [`es/else_finally.py`](es/else_finally.py)
- [`es/safe_average.py`](es/safe_average.py)
- [`es/try_basic.py`](es/try_basic.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python try_basic.py
```

### Reto

> Escribe ask_int(prompt, low, high), que repita la pregunta hasta recibir un entero entre low y high, y que lance ValueError si low es mayor que high.

**Solución** (se ve al principio del episodio 2.3):

- [`reto/es/ask_int.py`](reto/es/ask_int.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `ask_int`, con una ejecución que mete «tres», luego 15 y luego 4 en un rango de 1 a 10.

## English

**2.2 · Handling Errors**

### What you'll learn

1. Catching errors with try and except
2. else and finally
3. Raising your own errors with raise

### Cheat sheet

- An exception is an alarm: except answers it, and if nobody does, the program stops
- Catch only what you expect: except ValueError, never a bare except
- else if all went well, finally always; raise sets off your own alarm

### Files

- [`en/ask_rating.py`](en/ask_rating.py)
- [`en/average.py`](en/average.py)
- [`en/average_error_en_directo.py`](en/average_error_en_directo.py)
- [`en/bare.py`](en/bare.py)
- [`en/check.py`](en/check.py)
- [`en/else_finally.py`](en/else_finally.py)
- [`en/safe_average.py`](en/safe_average.py)
- [`en/try_basic.py`](en/try_basic.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python try_basic.py
```

### Challenge

> Write ask_int(prompt, low, high), which keeps asking until it gets a whole number between low and high, and raises ValueError if low is greater than high.

**Solution** (shown at the start of episode 2.3):

- [`reto/en/ask_int.py`](reto/en/ask_int.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
