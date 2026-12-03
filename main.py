#!/usr/bin/env python3
"""Sell a comb to a bald man in one line.

Writes a single dead-straight sales pitch to /output/entry.txt.
"""

import os

ENTRY = (
    # One line, dead straight: names the comb, gives the price, and the
    # laugh lands in the last few words — the guarantee is trivially true.
    "Premium comb, only $3: fine teeth, smooth glide, and a lifetime "
    "guarantee it will never once get stuck in your hair."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
