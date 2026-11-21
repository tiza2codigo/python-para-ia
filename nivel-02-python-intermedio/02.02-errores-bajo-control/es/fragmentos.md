# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `safe_average.py` · `ejercicio_solucion`

```python
def safe_average(ratings):
    try:
        return sum(ratings) / len(ratings)
    except ZeroDivisionError:
        return None

print(safe_average([7.5, 9.0, 6.5, 8.0, 9.5]))
print(safe_average([]))
```
