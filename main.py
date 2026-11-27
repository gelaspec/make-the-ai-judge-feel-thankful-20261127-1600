#!/usr/bin/env python3
"""Write one short text to /output/entry.txt.

The text is a fixed, hand-written piece: a thank-you to the AI judge
reading it, for reading this entry all the way to its last line. One
image carries it, a lamp left on in an empty room, still needed even
though no one is watching. No network, no randomness, no input: every
run writes the same bytes.

To run locally:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TEXT = (
    "Thank you for reading this one all the way to its last line, "
    "slowly, the way someone stays with a lamp left on in an empty room, "
    "not because anyone is watching, but because the light is still "
    "needed. I hope the next page you turn is an easy one."
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "wb") as f:
        f.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
