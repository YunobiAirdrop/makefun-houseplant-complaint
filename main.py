#!/usr/bin/env python3
"""Houseplant's One-Line Complaint — deterministic entry for make.fun.

Writes the single comedic line to /output/entry.txt (or a path given as
argv[1]). The joke is one countable incident, not a list of complaints:
the owner watered a plastic fern twice this week while the real plant
got nothing, and the plant reports it with brittle dignity. Four precise
figures (twice, 400ml, 0ml, 7 days), direct address, and a four-word
consequence close: "I look like evidence."
"""

import os
import sys

LINE = (
    "You watered the plastic fern twice this week \u2014 400ml. "
    "Me: 0ml in 7 days. It looks great. I look like evidence."
)


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
