# 9.2 · Experimentos y modelos versionados / Experiments and Versioned Models

[Castellano](#castellano) · [English](#english) · [← IA en producción / AI in Production](../README.md)

## Castellano

**9.2 · Experimentos y modelos versionados**

### Qué aprenderás

1. Guardar modelos con su versión
2. Registrar experimentos con MLflow
3. Comparar entrenamientos en el panel

### Chuleta

- Modelo = datos, código, parámetros y métricas
- MLflow apunta cada ejecución y su modelo
- El registro da versiones: carga rating, versión 5

### Archivos

- [`es/scripts/experiments.py`](es/scripts/experiments.py)
- [`es/scripts/predict.py`](es/scripts/predict.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python scripts/experiments.py
```

Paquetes que usa: `uv add mlflow pandas scikit-learn`

### Reto

> Registra también el tiempo de entrenamiento como métrica y ordena las ejecuciones por él.

**Solución** (se ve al principio del episodio 9.3):

- [`reto/es/scripts/experiments.py`](reto/es/scripts/experiments.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el tiempo como métrica y la búsqueda ordenada, con la salida real.

## English

**9.2 · Experiments and Versioned Models**

### What you'll learn

1. Saving models with a version
2. Tracking experiments with MLflow
3. Comparing training runs in the dashboard

### Cheat sheet

- Model = data, code, parameters, metrics
- MLflow records every run and its model
- The registry adds versions: load rating, version 5

### Files

- [`en/scripts/experiments.py`](en/scripts/experiments.py)
- [`en/scripts/predict.py`](en/scripts/predict.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python scripts/experiments.py
```

Packages it uses: `uv add mlflow pandas scikit-learn`

### Challenge

> Also log the training time as a metric, and sort the runs by it.

**Solution** (shown at the start of episode 9.3):

- [`reto/en/scripts/experiments.py`](reto/en/scripts/experiments.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
