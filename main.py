"""The Friday Ship Lie-Off — one line, at most 140 characters.

The entry is the most convincing lie a developer tells themselves
right before shipping on a Friday: the lie that gets the ship
button pressed. This program writes that line to entry.txt.
"""

import os
from pathlib import Path

MAX_CHARS = 140

SETUP = "It's Friday, and it's only a one-line change."
ECHO = " One line."
PUNCH = " A single, beautiful, definitely-not-load-bearing line. Ship it."

LINE = SETUP + ECHO + PUNCH


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/tmp"
    return Path(raw)


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(LINE)} characters, over the {MAX_CHARS} cap"
        )
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
