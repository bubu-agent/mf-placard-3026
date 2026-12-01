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


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text and not text.isspace()
    assert "\n" not in text  # a single sentence, one line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
