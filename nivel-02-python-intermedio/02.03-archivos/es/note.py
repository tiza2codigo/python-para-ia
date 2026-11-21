from pathlib import Path

note = Path("note.txt")
note.write_text("Ver Matrix el sábado", encoding="utf-8")
print(note.read_text(encoding="utf-8"))
