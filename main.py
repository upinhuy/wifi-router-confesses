#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's first confession — one sentence, one line — to
/output/entry.txt. No dependencies, no input, no network.
"""

import os

CONFESSION = (
    "Every night I die at the climax because I have spent four years "
    "buffering the same film, and I have decided the ending is mine."
)


def main() -> None:
    # Gate check, mirroring the competition gate: UTF-8, 1-280 chars,
    # a single line, not only whitespace.
    line = CONFESSION.strip()
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
