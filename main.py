#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single confessional line to /output/entry.txt.
"""

import os

LINE = (
    '"Play hard to get," said my dating coach. '
    "I'm 42, and my only match is a squirrel named Maybe."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
