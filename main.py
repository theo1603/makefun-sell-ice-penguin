"""Sell ice to a penguin in one line.

Writes the pitch line to /output/entry.txt. Deterministic: the same
line is written on every run.
"""

import os

LINE = (
    "Look, I know \u2014 selling ice to a penguin. But this is "
    "single-origin glacier reserve, aged 10,000 years, hand-chipped, "
    "and your neighbours are already pretending they own it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
