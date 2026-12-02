#!/usr/bin/env python3
"""Placard from 3026 — museum copy for a 2026 microwave oven.

Writes one sentence of deadpan curatorial copy to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, not only whitespace.
"""
import os

SENTENCE = (
    "The microwave oven heated food by filling a steel box with invisible waves "
    "for exactly two minutes, after which its owner was instructed to let the food "
    "stand for one minute, a ritual observed by everyone and understood by no one."
)


OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(text: str) -> None:
    """Enforce the entry contract: UTF-8 text, 1-280 characters, not only
    whitespace, a single sentence on one line."""
    if not text or not text.strip():
        raise ValueError("entry must be non-empty and not only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if "\n" in text or "\r" in text:  # a single sentence, one line
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    text = SENTENCE.strip()
    validate(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
