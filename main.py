#!/usr/bin/env python3
"""Write the one-line cat description to the bounty output path."""

import os

# Porcelain-round guard: keep this to a single measured line, no garnish.
LINE = "Mochi is a white, round, gemoy cat named for the rice cake — not as a metaphor, but as a measurement."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
