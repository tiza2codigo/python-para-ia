# 5.2 · scikit-learn y la división train/test / scikit-learn and the Train/Test Split

[Castellano](#castellano) · [English](#english) · [← Machine learning clásico / Classical Machine Learning](../README.md)

## Castellano

**5.2 · scikit-learn y la división train/test**

### Qué aprenderás

1. Cómo se usa scikit-learn: fit, predict y score
2. Por qué se separan entrenamiento y test
3. Un primer modelo en diez líneas

### Chuleta

- Separa siempre: estudia con unos datos y examina con otros
- Todos los modelos: crear, fit, predict y score
- Compara siempre con un modelo tonto: es el listón

### Archivos

- [`es/first_model.py`](es/first_model.py)
- [`es/oops.py`](es/oops.py)
- [`es/splits.py`](es/splits.py)
- [`es/tree.py`](es/tree.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python oops.py
```

Paquetes que usa: `uv add numpy scikit-learn`

### Reto

> Entrena un DummyClassifier(strategy="most_frequent") sobre los gustos de Leo y di qué accuracy saca en test.

**Solución** (se ve al principio del episodio 5.3):

- [`reto/regression.ipynb`](reto/regression.ipynb)

*Cómo se resuelve:* el `DummyClassifier` y su accuracy real en test, como listón.

## English

**5.2 · scikit-learn and the Train/Test Split**

### What you'll learn

1. How scikit-learn works: fit, predict and score
2. Why you split training and test data
3. A first model in ten lines

### Cheat sheet

- Always split: study on some data, take the exam on other data
- Every model: create, fit, predict and score
- Always compare with a dumb model: that's the bar

### Files

- [`en/first_model.py`](en/first_model.py)
- [`en/oops.py`](en/oops.py)
- [`en/splits.py`](en/splits.py)
- [`en/tree.py`](en/tree.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python oops.py
```

Packages it uses: `uv add numpy scikit-learn`

### Challenge

> Train a DummyClassifier(strategy="most_frequent") on Leo's likes and find out what accuracy it gets on the test set.

**Solution** (shown at the start of episode 5.3):

- [`reto/regression.ipynb`](reto/regression.ipynb)
