# 7.3 · La atención, en la pizarra / Attention on the Whiteboard

[Castellano](#castellano) · [English](#english) · [← NLP y Transformers / NLP and Transformers](../README.md)

## Castellano

**7.3 · La atención, en la pizarra**

### Qué aprenderás

1. Consultas, claves y valores
2. Autoatención: cada palabra mira a todas
3. Calcular la atención con NumPy

### Chuleta

- La consulta se compara con las claves y se lleva una mezcla de los valores
- Los pesos salen de la softmax y cada fila suma 1
- Autoatención: cada palabra mira a todas; con máscara, solo atrás

### Archivos

- [`es/attention.py`](es/attention.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python attention.py
```

Paquetes que usa: `uv add numpy`

### Reto

> Convierte tu cálculo en una función attention(Q, K, V, mask=None) y pruébala con y sin máscara causal.

**Solución** (se ve al principio del episodio 7.4):

- [`reto/es/attention.py`](reto/es/attention.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `attention(Q, K, V, mask)` con las dos salidas reales.

## English

**7.3 · Attention on the Whiteboard**

### What you'll learn

1. Queries, keys, and values
2. Self-attention: every word looks at all
3. Computing attention with NumPy

### Cheat sheet

- The query is compared with the keys and takes home a mix of the values
- The weights come from the softmax; each row adds up to 1
- Self-attention: every word looks at all; with a mask, only back

### Files

- [`en/attention.py`](en/attention.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python attention.py
```

Packages it uses: `uv add numpy`

### Challenge

> Turn your calculation into a function attention(Q, K, V, mask=None) and test it with and without a causal mask.

**Solution** (shown at the start of episode 7.4):

- [`reto/en/attention.py`](reto/en/attention.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
