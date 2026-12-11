#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one single-line excuse (167 characters) to /output/entry.txt.
The joke: the excuse names the exact thing that differed — a hand-edited
.env from March that still says DEMO_MODE=true — plus the exact hour it
broke and the exact person watching: the CEO double-clicking Pay at
3:07 a.m. while the author watched it charge twice.
"""

import os

# One line, 167 characters: the excuse right after "it works on my machine"
# when it clearly does not work anywhere else. Specific confession beats a
# generic one — the exact env var, the exact hour, the exact watcher.
LINE = (
    "It works on my machine because DEMO_MODE=true is still in the .env "
    "I hand-edited in March, and the CEO double-clicked Pay at 3:07 a.m. "
    "while I watched it charge twice."
)


def main():
    text = LINE.strip()
    # Gate, mirroring the competition's sealed scorer: UTF-8 text of
    # 1-200 characters, not only whitespace, a single line.
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate"
    assert text and not text.isspace(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
