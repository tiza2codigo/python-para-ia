# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `demo_instalar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add chromadb sentence-transformers
Resolved 125 packages in 458ms
Installed 50 packages in 1.38s
 + aiohappyeyeballs==2.7.1
 …
 + chromadb==1.5.9
 …
 + onnxruntime==1.32.0
 …
 + websockets==17.4
```

**terminal** · `demo_indexa_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python index.py
5000 synopses indexed in 134 s
```

**terminal** · `demo_resultados`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python search.py
0.67  The Dream of the Desert (Sci-Fi, 2024)
      A gentleman thief is left adrift on a spaceship after losing contact with Earth
0.67  The Mirror and the Clock (Sci-Fi, 1978)
      A gentleman thief is left adrift on a spaceship after losing contact with Earth
0.67  Iris's Codex (Sci-Fi, 2016)
      A gentleman thief is left adrift on a spaceship after losing contact with Earth
0.66  Dario and the Bridge (Sci-Fi, 2015)
      An astronaut is left adrift on a spaceship after losing contact with Earth
0.64  The Broken Moon (Sci-Fi, 2017)
      A gentleman thief is left adrift on a spaceship after losing contact with Earth
```

**terminal** · `conversacion_prueba`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python keywords.py
'a ship lost in space'                 0  {}
'a'                                 5000  {'Drama': 1058, 'Comedy': 910}
'ship'                               105  {'Sci-Fi': 105}
'lost'                               104  {'Adventure': 104}
'in'                                4517  {'Drama': 910, 'Comedy': 910}
'space'                              105  {'Sci-Fi': 105}
```

**terminal** · `ejercicio_solucion`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python filters.py
0.67  The Dream of the Desert (Sci-Fi, 2024)
      A gentleman thief is left adrift on a spaceship after losing contact with Earth
0.67  Iris's Codex (Sci-Fi, 2016)
      A gentleman thief is left adrift on a spaceship after losing contact with Earth
0.64  The Broken Moon (Sci-Fi, 2017)
      A gentleman thief is left adrift on a spaceship after losing contact with Earth
---
0.40  The Dream of the Summer (Animation, 2022)
      A timid dragon at a polar research station learns to fly with the help of an as
tronaut
0.39  Lola and the Dream (Animation, 2005)
      A timid dragon in an abandoned hotel learns to fly with the help of an astronau
t
0.36  The Silence of the Storm (Animation, 2020)
      A family of foxes in an abandoned hotel must move when the machines arrive
```
