#!/usr/bin/env python3
"""Late Line, Big Laugh -- make.fun entry.

Writes the single funniest excuse for being late to work to
/output/entry.txt.
"""

import os

LINE = "My dog swallowed my car keys, and the vet's first available appointment was 8:30."


def main():
    words = LINE.split()
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert len(words) <= 20, "entry must be at most 20 words"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
