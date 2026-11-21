# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `demo_terminal`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python next_token.py
parameters: 494032768
vocabulary: 151665
context:    32768
ids:    [80586, 594, 6930, 5700, 374]
tokens: ['Ana', "'s", ' favorite', ' movie', ' is']
       ' '  91.80%
      ' x'   7.52%
      ' X'   0.23%
     ' on'   0.06%
 ' having'   0.04%
```

**terminal** · `demo_apuestas`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python next_token.py
parameters: 494032768
vocabulary: 151665
context:    32768
ids:    [80586, 594, 6930, 5700, 374]
tokens: ['Ana', "'s", ' favorite', ' movie', ' is']
       ' '  91.80%
      ' x'   7.52%
      ' X'   0.23%
     ' on'   0.06%
 ' having'   0.04%
```

**terminal** · `ejercicio_resultado`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python generate.py
temperature 0.2
  … 30 hours long. She only watched 0.6 of it
  … 30 hours long. She only watched 0.5 of it
  … 30 hours long. She only watched 0.5 of it
temperature 1.2
  … 3 hours long. She decides to watch it for x% of an
  … x hours long. She is supposed to watch it 4 times. She
  … 3 hours long, and Brad's favorite movie is 2 hours long
```
