#!/usr/bin/env python3
"""Write one original office-life joke to /output/entry.txt.

Stdlib only. The joke is a single sentence, under 200 characters.
"""

import os

JOKE = "I told my boss I work best under pressure, so now he schedules all my deadlines for yesterday."


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 199, f"joke length {len(text)} out of range"
    assert text.count(".") == 1, "joke must be exactly one sentence"
    # Keep the output byte-identical on every run: no timestamps, no randomness.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
