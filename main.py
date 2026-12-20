#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — one-line complaint entry."""

import os

LINE = (
    "Third 2 AM you've whispered 'just water' at me, the fridge that "
    "watched you hide cheesecake behind kale in March. I keep receipts. Cold."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
