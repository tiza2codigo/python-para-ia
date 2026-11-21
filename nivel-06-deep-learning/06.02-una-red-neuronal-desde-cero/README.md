# 6.2 · Una red neuronal desde cero / A Neural Network from Scratch

[Castellano](#castellano) · [English](#english) · [← Deep learning / Deep Learning](../README.md)

## Castellano

**6.2 · Una red neuronal desde cero**

### Qué aprenderás

1. Propagación hacia delante
2. La función de pérdida
3. Retropropagación: cómo aprende la red

### Chuleta

- Hacia delante: matrices y activaciones, capa a capa
- La pérdida resume en un número cuánto se equivoca la red
- Hacia atrás: la regla de la cadena reparte la culpa a cada peso

### Archivos

- [`es/xor_hand.py`](es/xor_hand.py)
- [`es/xor_net.py`](es/xor_net.py)
- [`es/xor_net_oculta_1.py`](es/xor_net_oculta_1.py)
- [`es/xor_net_oculta_2.py`](es/xor_net_oculta_2.py)
- [`es/xor_net_oculta_8.py`](es/xor_net_oculta_8.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python xor_hand.py
```

Paquetes que usa: `uv add numpy`

### Reto

> Añade a tu red el cálculo de la accuracy cada 1.000 épocas y que se pare sola al llegar al 100 %.

**Solución** (se ve al principio del episodio 6.3):

- [`reto/es/xor_net.py`](reto/es/xor_net.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* la parada al llegar al 100 %, con la época real.

## English

**6.2 · A Neural Network from Scratch**

### What you'll learn

1. Forward propagation
2. The loss function
3. Backpropagation: how the network learns

### Cheat sheet

- Forward: matrices and activations, layer by layer
- The loss sums up in one number how wrong the network is
- Backward: the chain rule gives each weight its share of the blame

### Files

- [`en/xor_hand.py`](en/xor_hand.py)
- [`en/xor_net.py`](en/xor_net.py)
- [`en/xor_net_oculta_1.py`](en/xor_net_oculta_1.py)
- [`en/xor_net_oculta_2.py`](en/xor_net_oculta_2.py)
- [`en/xor_net_oculta_8.py`](en/xor_net_oculta_8.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python xor_hand.py
```

Packages it uses: `uv add numpy`

### Challenge

> Add an accuracy check to your network every 1,000 epochs, and make it stop on its own when it hits 100%.

**Solution** (shown at the start of episode 6.3):

- [`reto/en/xor_net.py`](reto/en/xor_net.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
