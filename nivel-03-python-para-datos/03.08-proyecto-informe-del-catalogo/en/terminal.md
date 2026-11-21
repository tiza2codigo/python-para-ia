# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `exportar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add --dev nbconvert
Resolved 80 packages in 69ms
Installed 21 packages in 101ms
 + nbconvert==7.17.2
PS C:\Users\leo\curso-python-ia\cinebot> uv run jupyter nbconvert --to html report.ipynb
[NbConvertApp] Converting notebook report.ipynb to html
[NbConvertApp] WARNING | Alternative text is missing on 4 image(s).
[NbConvertApp] Writing 440713 bytes to report.html
PS C:\Users\leo\curso-python-ia\cinebot> uv run jupyter nbconvert --to html --no-input --output summary report.ipynb
[NbConvertApp] Converting notebook report.ipynb to html
[NbConvertApp] WARNING | Alternative text is missing on 4 image(s).
[NbConvertApp] Writing 423010 bytes to summary.html
```
