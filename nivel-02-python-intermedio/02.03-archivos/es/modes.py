from pathlib import Path

path = Path("log.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write("Matrix\n")
with open(path, "a", encoding="utf-8") as f:
    f.write("Coco\n")
print(path.read_text(encoding="utf-8"))
