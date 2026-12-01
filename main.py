#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes a single unpopular food opinion (one line, one sentence, under
180 characters) to /output/entry.txt, and prints it to stdout. The line
is 113 characters and 18 words: cilantro tastes like soap, and the
people who praise it are only defending a recipe that told them to.
"""

import os
import sys

LINE = (
    "Nobody actually likes cilantro; everyone just pretends the soap "
    "taste is 'fresh' because the recipe told them to."
)


def main() -> None:
    text = LINE
    if not 1 <= len(text) <= 180:
        print(f"line is {len(text)} chars, must be 1-180", file=sys.stderr)
        sys.exit(1)
    if "\n" in text:
        print("line must be a single line", file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError as exc:  # local run without a harness /output dir
        print(f"could not write /output/entry.txt: {exc}", file=sys.stderr)
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
