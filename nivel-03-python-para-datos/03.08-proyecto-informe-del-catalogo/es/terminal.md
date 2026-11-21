# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `exportar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add --dev nbconvert
Resolved 80 packages in 229ms
Installed 21 packages in 123ms
 + nbconvert==7.17.2
PS C:\Users\leo\curso-python-ia\cinebot> uv run jupyter nbconvert --to html report.ipynb
[NbConvertApp] Converting notebook report.ipynb to html
[NbConvertApp] WARNING | Alternative text is missing on 4 image(s).
[NbConvertApp] Writing 437194 bytes to report.html
PS C:\Users\leo\curso-python-ia\cinebot> uv run jupyter nbconvert --to html --no-input --output summary report.ipynb
[NbConvertApp] Converting notebook report.ipynb to html
[NbConvertApp] WARNING | Alternative text is missing on 4 image(s).
[NbConvertApp] Writing 419481 bytes to summary.html
```
