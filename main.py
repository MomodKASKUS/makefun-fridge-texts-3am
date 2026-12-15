import os
from pathlib import Path

ENTRY = "it's 3am. you opened me twice, took nothing, and sighed. the cheese is starting to take it personally."

# Gate: one line, 1-160 characters, not only whitespace.
assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160 and ENTRY.strip()

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(ENTRY)
