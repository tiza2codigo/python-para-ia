# 6.3 · PyTorch I: tensores y GPU / PyTorch I: Tensors and GPU

[Castellano](#castellano) · [English](#english) · [← Deep learning / Deep Learning](../README.md)

## Castellano

**6.3 · PyTorch I: tensores y GPU**

### Qué aprenderás

1. Tensores: arrays con superpoderes
2. CPU, GPU y Google Colab
3. Autograd: las derivadas, solas

### Chuleta

- Un tensor es un array que puede vivir en la GPU
- La GPU hace miles de cuentas a la vez: .to(device)
- Autograd apunta el grafo y backward() deriva

### Archivos

- [`es/colab.ipynb`](es/colab.ipynb)
- [`es/cronometro.ipynb`](es/cronometro.ipynb)
- [`es/ejercicio.ipynb`](es/ejercicio.ipynb)
- [`es/timing.ipynb`](es/timing.ipynb)

### Cómo ejecutarlo

Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add numpy torch`

### Reto

> Reescribe tu red de XOR con nn.Linear y torch.optim.SGD, sin actualizar los pesos a mano.

**Solución** (se ve al principio del episodio 6.4):

- [`reto/es/colab.ipynb`](reto/es/colab.ipynb)

*Cómo se resuelve:* XOR con `nn.Linear` y `SGD`, con la salida real.

## English

**6.3 · PyTorch I: Tensors and GPU**

### What you'll learn

1. Tensors: arrays with superpowers
2. CPU, GPU and Google Colab
3. Autograd: derivatives for free

### Cheat sheet

- A tensor is an array that can live on the GPU
- The GPU does thousands of sums at once: .to(device)
- Autograd records the graph and backward() differentiates

### Files

- [`en/colab.ipynb`](en/colab.ipynb)
- [`en/cronometro.ipynb`](en/cronometro.ipynb)
- [`en/ejercicio.ipynb`](en/ejercicio.ipynb)
- [`en/timing.ipynb`](en/timing.ipynb)

### How to run it

The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add numpy torch`

### Challenge

> Rewrite your XOR network with nn.Linear and torch.optim.SGD, without updating the weights by hand.

**Solution** (shown at the start of episode 6.4):

- [`reto/en/colab.ipynb`](reto/en/colab.ipynb)
