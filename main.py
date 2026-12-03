#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the melting face -- to /output/entry.txt,
showing what a wallet looks like today: the portfolio is melting.
Pure Python standard library, deterministic, no trailing newline.
"""

import os

EMOJI = "\U0001fae0"  # U+1FAE0 MELTING FACE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
