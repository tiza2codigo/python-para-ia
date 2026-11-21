# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `demo_ejecuta`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python descent.py
[11.3  9.6  9.8  9.   6.3  5.8  5.8  4.6  3.9  2.5]
   0  w=0  b=0  mse=54.65
   1  w=1.199  b=0.2744  mse=38.05
  10  w=0.6305  b=1.075  mse=26.02
 100  w=-0.2038  b=6.904  mse=5.928
1000  w=-0.9402  b=12.03  mse=0.2893
```

**terminal** · `error_tasa`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python descent.py
   0  w=0  b=0  mse=54.65
   1  w=5.994  b=1.372  mse=1152
  10  w=-1.776e+08  b=-2.552e+07  mse=1.266e+18
 100  w=-3.216e+83  b=-4.62e+82  mse=4.148e+168
C:\Users\leo\curso-python-ia\cinebot\.venv\Lib\site-packages\numpy\_core\_methods.py:132: RuntimeWarning: overflow encountered in reduce
  ret = umr_sum(arr, axis, dtype, out, keepdims, where=where)
C:\Users\leo\curso-python-ia\cinebot\descent.py:14: RuntimeWarning: overflow encountered in square
  mse = (error ** 2).mean()
C:\Users\leo\curso-python-ia\cinebot\descent.py:19: RuntimeWarning: invalid value encountered in scalar subtract
  w = w - lr * dw
1000  w=nan  b=nan  mse=nan
```

**terminal** · `buscar_tasa`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python descent.py
[11.3  9.6  9.8  9.   6.3  5.8  5.8  4.6  3.9  2.5]
   0  w=0  b=0  mse=54.65
   1  w=1.798  b=0.4116  mse=74.02
  10  w=-15.83  b=-0.8242  mse=1.08e+04
 100  w=-1.44e+13  b=-2.069e+12  mse=8.317e+27
1000  w=-3.943e+132  b=-5.664e+131  mse=6.236e+266
```

**terminal** · `buscar_tasa`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python descent.py
[11.3  9.6  9.8  9.   6.3  5.8  5.8  4.6  3.9  2.5]
   0  w=0  b=0  mse=54.65
   1  w=0.5994  b=0.1372  mse=31.59
  10  w=0.7014  b=0.6022  mse=28.29
 100  w=0.1837  b=4.206  mse=13.42
1000  w=-0.9151  b=11.86  mse=0.296
```

**terminal** · `ejercicio_solucion`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python descent.py
1000  w=-0.9402  b=12.03  mse=0.2893
descenso: -0.94 12.031
polyfit: [-0.941 12.033]
semana 11: 1.69
```
