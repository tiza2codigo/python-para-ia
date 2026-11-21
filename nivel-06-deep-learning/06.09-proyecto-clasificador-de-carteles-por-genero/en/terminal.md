# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 3 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Guess genre · 8 Quit
Option: 7
Poster path: data/posters/scifi/0270.png
Looks like Sci-Fi, at 82%
```

**terminal** · `uv_add`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add torch torchvision
Resolved 49 packages in 846ms
Installed 13 packages in 33.23s
 + pillow==13.0.0
 + torch==2.15.0
 + torchvision==0.29.2
```

**terminal** · `sesion`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 3 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Guess genre · 8 Quit
Option: 7
Poster path: data/posters/scifi/0270.png
Looks like Sci-Fi, at 82%
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Guess genre · 8 Quit
Option: 7
Poster path: data/poster/horror/0255.png
I can't find that file.
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Guess genre · 8 Quit
Option: 8
See you soon!
```

**terminal** · `test_pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 17 items

tests\test_collection.py .....                       [ 29%]
tests\test_ml.py ....                                [ 52%]
tests\test_movie.py ....                             [ 76%]
tests\test_storage.py ...                            [ 94%]
tests\test_vision.py .                               [100%]

=================== 17 passed in 16.18s ===================
```

**terminal** · `conversacion_1`

```text
Poster path: leo.png
Looks like Comedy, at 71%
Poster path: ana.png
Looks like Romance, at 34%
```
