#!/usr/bin/env python3
"""One Line, 2027 — Frey's entry.

Writes a single bold sentence (at most 200 characters) predicting
Bitcoin in 2027 to /output/entry.txt. Deterministic: no network,
no randomness, no timestamps.
"""

import os

ENTRY = "Bitcoin reclaims $100,000 by June 2027, because the quantum panic that sold it to $40,833 is exactly the discount patient money waited a year to buy."


def main() -> None:
    # Gate: the sealed scorer requires /output/entry.txt to be UTF-8
    # text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
