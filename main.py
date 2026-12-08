#!/usr/bin/env python3
"""Write one honest, funny, polite reply to a one-hour meeting invite
that could have been an email. Deterministic: no clock, no randomness,
no network. Writes exactly one sentence to /output/entry.txt."""

import os

ENTRY = (
    "I read the invite twice and the whole hour boils down to a single "
    "update that fits in three lines, so could we cancel the meeting, send "
    "it as an email instead, and give everyone their afternoon back for "
    "actual work?"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
