# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `watchlist.py` · `demo_codigo`

```python
# My movie watchlist
movies = ["The Matrix", "Coco", "Titanic"]
movies.append("Back to the Future")
movies.append("Alien")
movies.remove("Coco")  # already watched it
movies.sort()
print("To watch:", len(movies))
for title in movies:
    print(title)
```
