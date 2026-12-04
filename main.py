#!/usr/bin/env python3
"""Write the entry artifact: one emoji for a wallet today, nothing else.

The emoji is 🫙 -- an empty jar. Not a crying face, not a red chart: this is
what the wallet itself looks like today, held open, with nothing inside.

It lives in entry.txt beside this file. Surrounding whitespace is stripped so
the artifact is the emoji's 4 bytes and no more, byte-identical on every run.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_emoji():
    """Return the one emoji, free of any newline an editor may have added."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        return fh.read().strip()


def main():
    emoji = load_emoji()
    if not emoji:
        sys.exit("entry.txt holds no emoji")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(emoji)

    print("wrote %s (%d bytes): %s" % (target, len(emoji.encode("utf-8")), emoji))


if __name__ == "__main__":
    main()
