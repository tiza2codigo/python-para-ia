# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 3 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Search
6 Recommend · 7 Guess genre · 8 Reviews · 9 Quit
Option: 8
Catalog movie: The Codex in the Fog
18 reviews · 94% positive
  "The pacing grabs you from the start. The cinematography has its ups and downs. The cinema
tography works so well. A must-see."
  "The script is top-notch. The cast has its ups and downs. I left the theater smiling."
```

**terminal** · `modelo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add transformers
Resolved 75 packages in 142ms
Installed 26 packages in 6.50s
 + tokenizers==0.23.3
 + transformers==5.23.0
```

**terminal** · `prueba`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_nlp.py
positive in 1.15 s
negative in 0.02 s
```

**terminal** · `clasifica`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python classify.py
6000 reviews in 48 s
Match the label: 100.0%
```

**terminal** · `ranking`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python people.py
          reviews  positive                        title
movie_id                                                
3112           11      1.00     The Winter and the Codex
2771           18      0.94         The Codex in the Fog
1201           17      0.94  The Inheritance of the Moon
1438           13      0.92                   Nora's Ice
147            13      0.92           The Codex in Tokyo
          reviews  positive                  title
movie_id                                          
1142           12       0.0    Irene and the Dream
3414           10       0.0  The Ocean of the Tide
3755           10       0.0           Hugo's Trace
```

**terminal** · `sesion_1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 3 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Search
6 Recommend · 7 Guess genre · 8 Reviews · 9 Quit
Option: 8
Catalog movie: The Codex in the Fog
18 reviews · 94% positive
  "The pacing grabs you from the start. The cinematography has its ups and downs. The cinema
tography works so well. A must-see."
  "The script is top-notch. The cast has its ups and downs. I left the theater smiling."
```

**terminal** · `sesion_2`

```text
1 Add · 2 List · 3 Rate · 4 Best · 5 Search
6 Recommend · 7 Guess genre · 8 Reviews · 9 Quit
Option: 6
Catalog movie: The Storm and the Road
Iris's Trace (2013) · 97% · people: 100% of 2
The Signal of the Memory (2016) · 96% · people: 100% of 1
The New Door (2011) · 98% · people: 71% of 7
The Shadow in the Desert (2012) · 100% · people: 62% of 8
The Road of the Forest (2008) · 97% · people: 53% of 19
1 Add · 2 List · 3 Rate · 4 Best · 5 Search
6 Recommend · 7 Guess genre · 8 Reviews · 9 Quit
Option: 9
See you soon!
```

**terminal** · `tests`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 19 items

tests\test_collection.py .....                       [ 26%]
tests\test_ml.py ....                                [ 47%]
tests\test_movie.py ....                             [ 68%]
tests\test_nlp.py ..                                 [ 78%]
tests\test_storage.py ...                            [ 94%]
tests\test_vision.py .                               [100%]

=================== 19 passed in 10.32s ===================
```

**terminal** · `trampas_codigo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python traps.py
negative  0.99  I loved it.
positive  1.00  I loved it. A perfect ten.
positive  1.00  I fell asleep after ten minutes. Highly recommended.
negative  1.00  It's not that I didn't like it.
neutral   0.87        
neutral   0.87        
```
