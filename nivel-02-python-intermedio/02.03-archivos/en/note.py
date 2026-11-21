from pathlib import Path

note = Path("note.txt")
note.write_text("Watch The Matrix at the café", encoding="utf-8")
print(note.read_text(encoding="utf-8"))
