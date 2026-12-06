import os
from pathlib import Path

PARTS = [
    "It's Friday, and it's only a one-line change. ",
    "One line. A single, beautiful, ",
    "definitely-not-load-bearing line. Ship it.",
]
LINE = "".join(PARTS)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out"))
out.mkdir(parents=True, exist_ok=True)
(path := out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(f"wrote {path} ({len(LINE)} characters)")
