# Broke my resolution, briefly (read more)
ENTRY = "I already broke 'read more': I bought 12 books, read only the receipts, and rated the stack five stars for its potential."

try:
    from pathlib import Path
    target = Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")
except OSError:
    pass

print(ENTRY)
