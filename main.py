#!/usr/bin/env python3
"""Entry for make.fun's "Funniest One-Line Excuse for Being Late" bounty.

Writes one line (at most 200 characters) to /output/entry.txt:
a polite wave at a neighbour that turned into the season finale
of their divorce.
"""

import os

LINE = (
    "Sorry I'm late — I waved at my neighbor and got trapped in the "
    "season finale of their divorce, and there was no skipping the recap."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
