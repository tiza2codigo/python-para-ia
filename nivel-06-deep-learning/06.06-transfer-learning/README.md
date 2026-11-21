# 6.6 · Transfer learning / Transfer Learning

[Castellano](#castellano) · [English](#english) · [← Deep learning / Deep Learning](../README.md)

## Castellano

**6.6 · Transfer learning**

### Qué aprenderás

1. Modelos preentrenados: ResNet
2. Congelar capas
3. Ajustar la última capa a tu problema

### Chuleta

- Un modelo preentrenado ya sabe ver: ResNet aprendió con ImageNet
- Congelar es requires_grad = False: sus pesos no se mueven
- Una última capa nueva aprende tu problema con pocos datos

### Archivos

- [`es/colab.ipynb`](es/colab.ipynb)

### Cómo ejecutarlo

Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add pillow torch torchvision`

Los carteles están en [`datos/carteles/`](../../datos/carteles).

### Reto

> Descongela el último bloque de ResNet (layer4) con una tasa de aprendizaje diez veces menor y compara.

**Solución** (se ve al principio del episodio 6.7):

- [`reto/es/colab.ipynb`](reto/es/colab.ipynb)

*Cómo se resuelve:* `layer4` descongelado con su tasa de aprendizaje y la comparación real.

## English

**6.6 · Transfer Learning**

### What you'll learn

1. Pretrained models: ResNet
2. Freezing layers
3. Fitting the last layer to your problem

### Cheat sheet

- A pretrained model already knows how to see: ResNet learned on ImageNet
- Freezing means requires_grad = False: those weights stay put
- A new last layer learns your problem from little data

### Files

- [`en/colab.ipynb`](en/colab.ipynb)

### How to run it

The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add pillow torch torchvision`

The posters are in [`datos/carteles/`](../../datos/carteles).

### Challenge

> Unfreeze ResNet's last block (layer4) with a learning rate ten times smaller, and compare.

**Solution** (shown at the start of episode 6.7):

- [`reto/en/colab.ipynb`](reto/en/colab.ipynb)
