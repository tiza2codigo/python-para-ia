# 4.3 · Derivadas sin miedo / Derivatives Without Fear

[Castellano](#castellano) · [English](#english) · [← Matemáticas para IA / Math for AI](../README.md)

## Castellano

**4.3 · Derivadas sin miedo**

### Qué aprenderás

1. Pendiente y derivada
2. La derivada como sensibilidad
3. El gradiente: una brújula montaña abajo

### Chuleta

- La derivada es la pendiente de la curva en un punto
- Mide la sensibilidad: (f(x + h) - f(x)) / h, con h pequeño
- El gradiente señala cuesta arriba; para bajar, menos el gradiente

### Archivos

- [`es/derivative.py`](es/derivative.py)
- [`es/gradient.py`](es/gradient.py)
- [`es/satisfaction.py`](es/satisfaction.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python derivative.py
```

### Reto

> Escribe numeric_gradient(f, x, y, h=1e-5). Úsalo para dar 3 pasos montaña abajo desde (0, 0), moviéndote cada vez 0,1 por el gradiente en sentido contrario.

**Solución** (se ve al principio del episodio 4.4):

- [`reto/es/gradient.py`](reto/es/gradient.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* los 3 pasos montaña abajo, con las posiciones reales acercándose a (3, −1).

## English

**4.3 · Derivatives Without Fear**

### What you'll learn

1. Slope and derivative
2. The derivative as sensitivity
3. The gradient: a downhill compass

### Cheat sheet

- The derivative is the slope of the curve at one point
- It measures sensitivity: (f(x + h) - f(x)) / h, with a small h
- The gradient points uphill; to go down, follow minus the gradient

### Files

- [`en/derivative.py`](en/derivative.py)
- [`en/gradient.py`](en/gradient.py)
- [`en/satisfaction.py`](en/satisfaction.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python derivative.py
```

### Challenge

> Write numeric_gradient(f, x, y, h=1e-5) and use it to take 3 steps downhill from (0, 0), each time moving 0.1 times the gradient in the opposite direction.

**Solution** (shown at the start of episode 4.4):

- [`reto/en/gradient.py`](reto/en/gradient.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
