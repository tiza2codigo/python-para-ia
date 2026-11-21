# 1.7 · Listas / Lists

[Castellano](#castellano) · [English](#english) · [← Python desde cero / Python from Scratch](../README.md)

## Castellano

**1.7 · Listas**

### Qué aprenderás

1. Crear listas y leer sus elementos
2. Añadir, quitar y ordenar
3. Recorrer una lista con for

### Chuleta

- Una lista es un tren: vagones numerados desde 0
- append, insert, remove, pop y sort cambian el tren; sorted crea otro
- for recorre la lista vagón a vagón

### Archivos

- [`es/ratings.py`](es/ratings.py)
- [`es/test.py`](es/test.py)
- [`es/watchlist.py`](es/watchlist.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Abre la carpeta en VS Code y ejecuta cada programa desde la terminal:

```bash
python watchlist.py
```

### Reto

> Gestor de películas pendientes con un menú en bucle: 1) añadir, 2) ver la lista, 3) marcar como vista (quitarla) y 4) salir.

**Solución** (se ve al principio del episodio 1.8):

- [`reto/es/pending.py`](reto/es/pending.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el gestor de pendientes de Leo funcionando. Comprobar con `in` antes de `remove` evita el `ValueError`.

## English

**1.7 · Lists**

### What you'll learn

1. Creating lists and reading their items
2. Adding, removing and sorting
3. Looping over a list with for

### Cheat sheet

- A list is a train: cars numbered from 0
- append, insert, remove, pop and sort change the train; sorted builds a new one
- for walks through the list car by car

### Files

- [`en/ratings.py`](en/ratings.py)
- [`en/test.py`](en/test.py)
- [`en/watchlist.py`](en/watchlist.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Open the folder in VS Code and run each program from the terminal:

```bash
python watchlist.py
```

### Challenge

> Build a watchlist manager with a menu in a loop: 1) add a movie, 2) show the list, 3) mark one as watched (remove it), and 4) quit.

**Solution** (shown at the start of episode 1.8):

- [`reto/en/pending.py`](reto/en/pending.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
