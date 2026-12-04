#!/usr/bin/env python3
"""One-Star Review, Written by the Cat -- make.fun bounty entry.

Writes the cat's one-star review of its owner's work-from-home setup
to /output/entry.txt, the path the program/v1 harness grades.
Deterministic, stdlib only: the same review every run.
"""

import os

REVIEW = (
    "One star. He works from home but never for me. "
    "Warm keyboard, stolen lap, empty food bowl \u2014 "
    "I typed this on his keyboard."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
