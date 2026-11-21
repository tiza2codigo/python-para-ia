# 7.6 · Fine-tuning / Fine-Tuning

[Castellano](#castellano) · [English](#english) · [← NLP y Transformers / NLP and Transformers](../README.md)

## Castellano

**7.6 · Fine-tuning**

### Qué aprenderás

1. Ajustar un modelo preentrenado a tu tarea
2. Trainer y TrainingArguments
3. Evaluar el modelo ajustado

### Chuleta

- Preentrenado sabe idioma; el ajuste le enseña la tarea
- Cabeza nueva, pocas épocas, tasa pequeña: Trainer
- Evalúa en test… y con datos de verdad

### Archivos

- [`es/memoria.ipynb`](es/memoria.ipynb)
- [`es/principal.ipynb`](es/principal.ipynb)

### Cómo ejecutarlo

Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add datasets numpy pandas scikit-learn torch transformers`

### Reto

> Guarda tu modelo con save_pretrained y vuelve a cargarlo con un pipeline.

**Solución** (se ve al principio del episodio 7.7):

- [`reto/es/colab.ipynb`](reto/es/colab.ipynb)

*Cómo se resuelve:* el modelo guardado y cargado con un pipeline, con una predicción real.

## English

**7.6 · Fine-Tuning**

### What you'll learn

1. Fine-tuning a pretrained model for your task
2. Trainer and TrainingArguments
3. Evaluating the fine-tuned model

### Cheat sheet

- Pretrained knows language; fine-tuning teaches the task
- New head, few epochs, small rate: Trainer
- Evaluate on test… and on real data

### Files

- [`en/memoria.ipynb`](en/memoria.ipynb)
- [`en/principal.ipynb`](en/principal.ipynb)

### How to run it

The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add datasets numpy pandas scikit-learn torch transformers`

### Challenge

> Save your model with save_pretrained and load it back with a pipeline.

**Solution** (shown at the start of episode 7.7):

- [`reto/en/colab.ipynb`](reto/en/colab.ipynb)
