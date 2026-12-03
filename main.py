#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the melting face -- to /output/entry.txt,
showing what a wallet looks like today: the portfolio is melting.
Pure Python standard library, deterministic, no trailing newline.

The text is validated before writing: it must be exactly one
grapheme (a single character), non-whitespace, and encodable as
valid UTF-8, so the entry can never silently contain extra content.
"""

import os

EMOJI = "\U0001fae0"  # U+1FAE0 MELTING FACE


def validate_single_grapheme(text):
    """Check text is exactly one non-whitespace grapheme, valid UTF-8."""
    if not isinstance(text, str):
        raise TypeError("entry must be a str, got %s" % type(text).__name__)
    if len(text) != 1:
        raise ValueError("entry must be exactly 1 character, got %d" % len(text))
    if text.isspace():
        raise ValueError("entry must not be whitespace")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    return text


def write_entry(text, path="/output/entry.txt"):
    """Write one validated grapheme to path, no trailing newline."""
    text = validate_single_grapheme(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    write_entry(EMOJI)


if __name__ == "__main__":
    main()
