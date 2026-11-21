# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `ml_sentiment`

```python
@cache
def movie_sentiment() -> pd.DataFrame:
```

## `tools_cache`

```python
from functools import lru_cache


@lru_cache(maxsize=256)
def get_movie(title: str) -> str:
```

## `tools_doc`

```python
"""CineBot's tools: the model asks for them and the program runs them."""
```
