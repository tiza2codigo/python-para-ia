from pathlib import Path

folder = Path("data")
path = folder / "movies.json"
print(path)
print(path.name, path.suffix)
print(path.exists())
