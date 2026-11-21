# 6.5 · Redes convolucionales / Convolutional Networks

[Castellano](#castellano) · [English](#english) · [← Deep learning / Deep Learning](../README.md)

## Castellano

**6.5 · Redes convolucionales**

### Qué aprenderás

1. Filtros y convolución
2. Pooling: un resumen por zonas
3. Cómo «ve» una CNN, capa a capa

### Chuleta

- Un filtro de 3 × 3 se desliza buscando un patrón
- Pooling: el máximo de cada zona de 2 × 2
- Capa a capa: bordes, formas y objetos

### Archivos

- [`es/colab.ipynb`](es/colab.ipynb)

### Cómo ejecutarlo

Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add torch torchvision`

### Reto

> Añade a tu CNN una tercera capa convolucional y comprueba si mejora en el mismo número de épocas.

**Solución** (se ve al principio del episodio 6.6):

- [`reto/es/colab.ipynb`](reto/es/colab.ipynb)

*Cómo se resuelve:* la tercera capa convolucional y su resultado real.

## English

**6.5 · Convolutional Networks**

### What you'll learn

1. Filters and convolution
2. Pooling: a summary by region
3. How a CNN “sees,” layer by layer

### Cheat sheet

- A 3 × 3 filter slides around looking for a pattern
- Pooling: the max of each 2 × 2 region
- Layer by layer: edges, shapes, objects

### Files

- [`en/colab.ipynb`](en/colab.ipynb)

### How to run it

The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add torch torchvision`

### Challenge

> Add a third convolutional layer to your CNN and check whether it does better in the same number of epochs.

**Solution** (shown at the start of episode 6.6):

- [`reto/en/colab.ipynb`](reto/en/colab.ipynb)
