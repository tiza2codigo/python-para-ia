# 6.8 · Secuencias y el camino a la atención / Sequences and the Road to Attention

[Castellano](#castellano) · [English](#english) · [← Deep learning / Deep Learning](../README.md)

## Castellano

**6.8 · Secuencias y el camino a la atención**

### Qué aprenderás

1. Redes recurrentes: leer en orden
2. LSTM: una libreta con puertas
3. Por qué se quedaban cortas, y la atención

### Chuleta

- Una RNN lee en orden y se pasa una nota a sí misma
- La LSTM añade una libreta con puertas: olvidar, apuntar y leer
- La atención mira todas las palabras a la vez

### Archivos

- [`es/colab.ipynb`](es/colab.ipynb)

### Cómo ejecutarlo

Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add pandas torch`

### Reto

> Entrena el generador solo con los títulos de terror y genera cinco.

**Solución** (se ve al principio del episodio 6.9):

- [`reto/es/colab.ipynb`](reto/es/colab.ipynb)

*Cómo se resuelve:* los títulos de terror generados, con la salida real.

## English

**6.8 · Sequences and the Road to Attention**

### What you'll learn

1. Recurrent networks: reading in order
2. LSTMs: a notebook with gates
3. Why they fell short, and attention

### Cheat sheet

- An RNN reads in order and passes itself a note
- An LSTM adds a notebook with gates: forget, write, read
- Attention looks at every word at once

### Files

- [`en/colab.ipynb`](en/colab.ipynb)

### How to run it

The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add pandas torch`

### Challenge

> Train the generator on horror titles only, and generate five.

**Solution** (shown at the start of episode 6.9):

- [`reto/en/colab.ipynb`](reto/en/colab.ipynb)
