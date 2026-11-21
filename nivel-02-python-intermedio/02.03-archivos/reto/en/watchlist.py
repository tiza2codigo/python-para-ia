from pathlib import Path

path = Path("watchlist.txt")
if path.exists():
    print("Already on your list:")
    for title in path.read_text(encoding="utf-8").splitlines():
        print("-", title)

with open(path, "a", encoding="utf-8") as file:
    while True:
        title = input("Movie (Enter to quit): ")
        if not title:
            break
        file.write(title + "\n")
