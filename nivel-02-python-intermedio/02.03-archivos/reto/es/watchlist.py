from pathlib import Path

path = Path("watchlist.txt")
if path.exists():
    print("Ya tenías:")
    for title in path.read_text(encoding="utf-8").splitlines():
        print("-", title)

with open(path, "a", encoding="utf-8") as file:
    while True:
        title = input("Película (Enter para salir): ")
        if not title:
            break
        file.write(title + "\n")
