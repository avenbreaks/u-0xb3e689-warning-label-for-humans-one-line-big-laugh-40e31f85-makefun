#!/usr/bin/env python3
"""Write a one-line safety warning label for human beings.

The label is a single line of 136 characters: a deadpan factory-style
warning for a creature that runs on caffeine, spite and four hours of
sleep, and that will narrate its own condition whether asked or not.
"""
import os

LABEL = (
    "WARNING: This human runs on caffeine, spite, and four hours of "
    "sleep. Do not shake. Do not ask how they are \u2014 they will tell "
    "you anyway."
)

text = LABEL.strip()
if not (1 <= len(text) <= 160):
    raise SystemExit(f"label must be 1-160 chars, got {len(text)}")
if "\n" in text or "\r" in text:
    raise SystemExit("label must be a single line")
if not text.strip():
    raise SystemExit("label must not be only whitespace")
if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
    raise SystemExit("label must not contain control characters")
if not text.startswith("WARNING:"):
    raise SystemExit("label must read as a warning label")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
