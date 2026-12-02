#!/usr/bin/env python3
"""Late Line, Big Laugh — entry program.

Writes one line, the funniest excuse for being late to work, to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 140
characters, a single line, not only white space.

Python 3.13, standard library only. No network, no input files.
"""

import os

EXCUSE = "My alarm went off, my phone seconded it, and my bed called a vote. I lost 2-1 — the bed is still gloating."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
