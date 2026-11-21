# 6.1 · La neurona artificial / The Artificial Neuron

[Castellano](#castellano) · [English](#english) · [← Deep learning / Deep Learning](../README.md)

## Castellano

**6.1 · La neurona artificial**

### Qué aprenderás

1. Pesos, sesgo y función de activación
2. La red como un equipo que vota
3. Capas: de una neurona a una red

### Chuleta

- Neurona: entradas por pesos, más el sesgo, y la activación
- Una capa es una matriz; la red es un equipo que vota
- Sin activación todo es una recta; con ella, cualquier forma

### Archivos

- [`es/logic.py`](es/logic.py)
- [`es/neuron.py`](es/neuron.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python neuron.py
```

Paquetes que usa: `uv add numpy`

### Reto

> Encuentra a mano los pesos de una red de dos capas que resuelva XOR (pista: XOR es OR y no AND).

**Solución** (se ve al principio del episodio 6.2):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* la red XOR con pesos a mano (OR, NAND y AND), con su tabla real.

## English

**6.1 · The Artificial Neuron**

### What you'll learn

1. Weights, bias, and activation functions
2. The network as a team that votes
3. Layers: from one neuron to a network

### Cheat sheet

- Neuron: inputs times weights, plus the bias, then the activation
- A layer is a matrix; a network is a team that votes
- Without activation it's all one line; with it, any shape

### Files

- [`en/logic.py`](en/logic.py)
- [`en/neuron.py`](en/neuron.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python neuron.py
```

Packages it uses: `uv add numpy`

### Challenge

> Find, by hand, the weights of a two-layer network that solves XOR (hint: XOR is OR and not AND).

**Solution** (shown at the start of episode 6.2):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
