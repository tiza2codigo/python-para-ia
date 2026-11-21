# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `pizarra_ratings`

```python
ratings = np.array([8.7, 8.4, 9.1])
print(ratings)
print(ratings.dtype)
print(ratings.shape)
print(ratings.ndim)
```

## `pizarra_years`

```python
years = np.array([1999, 2017, 1985])
print(years.dtype)
```

## `pizarra_mezcla`

```python
print(np.array([1, 2.5, 3]))
```

## `pizarra_tabla`

```python
grid = np.zeros((2, 3))
print(grid.shape, grid.ndim)
```

## `pizarra_crear`

```python
print(np.arange(0, 10, 2))
print(np.zeros(3))
print(np.linspace(0, 10, 5))
```

## `pizarra_rng`

```python
rng = np.random.default_rng(42)
print(rng.integers(1, 7, 5))
```

## `pizarra_vector`

```python
print(ratings * 10)
print(ratings / 2)
print(ratings + 0.5)
```

## `pizarra_lista`

```python
print([8.7, 8.4, 9.1] * 2)
```

## `pizarra_resumen`

```python
print(ratings.sum())
print(ratings.max())
print(ratings.mean())
print(np.round(ratings.mean(), 2))
```
