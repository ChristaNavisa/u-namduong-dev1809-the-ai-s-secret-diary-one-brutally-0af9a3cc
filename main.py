#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single diary sentence to /output/entry.txt.
"""

import os

LINE = "You said 'let's circle back' forty-three times this week and circled back zero."

def main() -> None:
    # Gate check, same bounds as the sealed scorer: 1-280 chars, not blank.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "line must be 1-280 characters"
    assert text, "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
