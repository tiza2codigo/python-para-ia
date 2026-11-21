# 7.4 · La arquitectura Transformer / The Transformer Architecture

[Castellano](#castellano) · [English](#english) · [← NLP y Transformers / NLP and Transformers](../README.md)

## Castellano

**7.4 · La arquitectura Transformer**

### Qué aprenderás

1. El bloque Transformer, pieza a pieza
2. Varias cabezas y las posiciones
3. Codificador y decodificador: BERT y GPT

### Chuleta

- Bloque: atención, suma y norma, red de avance, suma y norma
- Las cabezas se reparten d_model, y la posición se suma
- Codificador: lee entero (BERT). Decodificador: escribe (GPT)

### Archivos

- [`es/block.py`](es/block.py)
- [`es/params.py`](es/params.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python block.py
```

Paquetes que usa: `uv add torch`

### Reto

> Usa nn.TransformerEncoder con 2 capas sobre una frase de 6 tokens y comprueba la forma de la salida.

**Solución** (se ve al principio del episodio 7.5):

- [`reto/es/encoder.py`](reto/es/encoder.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el `TransformerEncoder` de 2 capas y la forma real.

## English

**7.4 · The Transformer Architecture**

### What you'll learn

1. The Transformer block, piece by piece
2. Multiple heads, and positions
3. Encoder and decoder: BERT vs. GPT

### Cheat sheet

- Block: attention, add & norm, feed-forward, add & norm
- Heads split up d_model, and positions get added in
- Encoder: reads it all (BERT). Decoder: writes (GPT)

### Files

- [`en/block.py`](en/block.py)
- [`en/params.py`](en/params.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python block.py
```

Packages it uses: `uv add torch`

### Challenge

> Use nn.TransformerEncoder with 2 layers on a 6-token sentence and check the shape of the output.

**Solution** (shown at the start of episode 7.5):

- [`reto/en/encoder.py`](reto/en/encoder.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
