# 5.3 · Regresión lineal / Linear Regression

[Castellano](#castellano) · [English](#english) · [← Machine learning clásico / Classical Machine Learning](../README.md)

## Castellano

**5.3 · Regresión lineal**

### Qué aprenderás

1. La recta y el plano de mejor ajuste
2. Medir el error: MSE, RMSE y R²
3. Leer los coeficientes

### Chuleta

- La mejor recta: mínimos cuadrados, de un salto
- RMSE, en puntos; R², cuánto mejora a la media
- Cada coeficiente: lo que suma su rasgo

### Archivos

- [`es/regression.ipynb`](es/regression.ipynb)

### Cómo ejecutarlo

Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add matplotlib numpy pandas scikit-learn`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Añade los votos, en logaritmo, a los rasgos de la nota y mira cuánto sube el R². ¿Es justo usarlos?

**Solución** (se ve al principio del episodio 5.4):

- [`reto/regression.ipynb`](reto/regression.ipynb)

*Cómo se resuelve:* el R² con y sin votos, con valores reales, y la reflexión sobre si es justo usarlos.

## English

**5.3 · Linear Regression**

### What you'll learn

1. The line and plane of best fit
2. Measuring error: MSE, RMSE and R²
3. Reading the coefficients

### Cheat sheet

- Best line: least squares, in one jump
- RMSE in points; R², how much it beats the mean
- Each coefficient: what its feature adds

### Files

- [`en/regression.ipynb`](en/regression.ipynb)

### How to run it

Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add matplotlib numpy pandas scikit-learn`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Add the votes, as a logarithm, to the rating features and see how much R² goes up. Is it fair to use them?

**Solution** (shown at the start of episode 5.4):

- [`reto/regression.ipynb`](reto/regression.ipynb)
