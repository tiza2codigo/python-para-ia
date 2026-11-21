# 6.4 · PyTorch II: tu primera red entrenada / PyTorch II: Your First Trained Network

[Castellano](#castellano) · [English](#english) · [← Deep learning / Deep Learning](../README.md)

## Castellano

**6.4 · PyTorch II: tu primera red entrenada**

### Qué aprenderás

1. nn.Module: tu red como una clase
2. Dataset y DataLoader: los datos por lotes
3. El bucle de entrenamiento y la evaluación

### Chuleta

- nn.Module: las piezas en init y el recorrido en forward
- DataLoader: el grifo que da los datos por lotes; una época, todos
- El bucle: predecir, pérdida, zero_grad, backward y step; y examen con eval y no_grad

### Archivos

- [`es/colab.ipynb`](es/colab.ipynb)

### Cómo ejecutarlo

Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add torch torchvision`

### Reto

> Añade una segunda capa oculta de 64 neuronas y compara la accuracy tras 3 épocas.

**Solución** (se ve al principio del episodio 6.5):

- [`reto/colab.ipynb`](reto/colab.ipynb)

*Cómo se resuelve:* la segunda capa oculta y la comparación real.

## English

**6.4 · PyTorch II: Your First Trained Network**

### What you'll learn

1. nn.Module: your network as a class
2. Dataset and DataLoader: data in batches
3. The training loop, and evaluation

### Cheat sheet

- nn.Module: the parts go in init, the path in forward
- DataLoader: the faucet that serves batches; one epoch is all of them
- The loop: predict, loss, zero_grad, backward, step; test with eval and no_grad

### Files

- [`en/colab.ipynb`](en/colab.ipynb)

### How to run it

The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add torch torchvision`

### Challenge

> Add a second hidden layer with 64 neurons and compare the accuracy after 3 epochs.

**Solution** (shown at the start of episode 6.5):

- [`reto/colab.ipynb`](reto/colab.ipynb)
