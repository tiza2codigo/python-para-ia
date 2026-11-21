# 5.10 · Proyecto: predictor y recomendador / Project: Predictor and Recommender

[Castellano](#castellano) · [English](#english) · [← Machine learning clásico / Classical Machine Learning](../README.md)

## Castellano

**5.10 · Proyecto: predictor y recomendador**

### Qué aprenderás

1. Un predictor de notas listo para usar
2. Un recomendador de películas parecidas
3. Guardar los modelos y usarlos en CineBot

### Chuleta

- Separa y mide: datos que no ha visto
- Elige modelo y métrica midiendo
- Pipelines sin fugas, guardados enteros

### Archivos

- [`es/compare.py`](es/compare.py)
- [`es/seen.py`](es/seen.py)
- [`es/similar.py`](es/similar.py)
- [`es/src/cinebot/cli.py`](es/src/cinebot/cli.py)
- [`es/src/cinebot/ml.py`](es/src/cinebot/ml.py)
- [`es/tests/test_ml.py`](es/tests/test_ml.py)
- [`es/train.py`](es/train.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python compare.py
```

Paquetes que usa: `uv add joblib numpy pandas pytest scikit-learn`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Escribe a mano la cuenta de tu regresión logística del 5.4: multiplica los rasgos de una película por coef_, suma intercept_, aplica la sigmoide y compara con predict_proba.

**Solución** (se ve al principio del episodio 6.1):

- [`reto/es/by_hand.py`](reto/es/by_hand.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:*

- la regresión logística hecha a mano.
- Los rasgos por `coef_`, más `intercept_`, pasados por la sigmoide, dan la misma probabilidad que `predict_proba` (salida real).
- Ana: «eso que acabas de escribir tiene nombre: es una neurona artificial».

## English

**5.10 · Project: Predictor and Recommender**

### What you'll learn

1. A ready-to-use rating predictor
2. A recommender for similar movies
3. Saving models and using them in CineBot

### Cheat sheet

- Split and measure on unseen data
- Pick the model and metric by measuring
- Leak-free pipelines, saved whole

### Files

- [`en/compare.py`](en/compare.py)
- [`en/seen.py`](en/seen.py)
- [`en/similar.py`](en/similar.py)
- [`en/src/cinebot/cli.py`](en/src/cinebot/cli.py)
- [`en/src/cinebot/ml.py`](en/src/cinebot/ml.py)
- [`en/tests/test_ml.py`](en/tests/test_ml.py)
- [`en/train.py`](en/train.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python compare.py
```

Packages it uses: `uv add joblib numpy pandas pytest scikit-learn`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Do the math of your logistic regression from 5.4 by hand: multiply a movie's features by coef_, add intercept_, apply the sigmoid and compare with predict_proba.

**Solution** (shown at the start of episode 6.1):

- [`reto/en/by_hand.py`](reto/en/by_hand.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
