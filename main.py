from pathlib import Path

# One sales line, written to the entry file.
line = "Librarian, for $19, batteries included, this megaphone lets you whisper 'shh' from your desk and still shame the man unwrapping crisps in Biography."

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")
