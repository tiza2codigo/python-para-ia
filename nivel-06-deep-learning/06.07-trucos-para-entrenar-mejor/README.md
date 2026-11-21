# 6.7 · Trucos para entrenar mejor / Tricks for Better Training

[Castellano](#castellano) · [English](#english) · [← Deep learning / Deep Learning](../README.md)

## Castellano

**6.7 · Trucos para entrenar mejor**

### Qué aprenderás

1. Dropout y batch normalization
2. Tasa de aprendizaje y parada temprana
3. Aumento de datos

### Chuleta

- Si validación se separa de entrenamiento, el modelo memoriza
- Dropout y BatchNorm van dentro de la red; la tasa y la parada, en el bucle
- Aumento de datos: solo en entrenamiento, nunca en validación

### Archivos

- [`es/colab.ipynb`](es/colab.ipynb)

### Cómo ejecutarlo

Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add torch torchvision`

### Reto

> Guarda el mejor modelo durante el entrenamiento: torch.save del state_dict cada vez que mejore la validación. Luego cárgalo con load_state_dict y compruébalo.

**Solución** (se ve al principio del episodio 6.8):

- [`reto/es/colab.ipynb`](reto/es/colab.ipynb)

*Cómo se resuelve:* el checkpoint del mejor modelo, guardado y cargado, con su salida real.

## English

**6.7 · Tricks for Better Training**

### What you'll learn

1. Dropout and batch normalization
2. Learning rate and early stopping
3. Data augmentation

### Cheat sheet

- When validation drifts from training, the model is memorizing
- Dropout and BatchNorm go inside the network; the rate and stopping, in the loop
- Data augmentation: training only, never validation

### Files

- [`en/colab.ipynb`](en/colab.ipynb)

### How to run it

The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add torch torchvision`

### Challenge

> Save the best model during training: torch.save the state_dict every time validation improves. Then load it back with load_state_dict and check it.

**Solution** (shown at the start of episode 6.8):

- [`reto/en/colab.ipynb`](reto/en/colab.ipynb)
