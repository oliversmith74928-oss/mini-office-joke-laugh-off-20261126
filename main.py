#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line office joke to /output/entry.txt.
Deterministic: the output is identical on every run.
"""

import os

JOKE = "My boss said we're a family, so I asked payroll when the inheritance kicks in."
# The punchline turns the corporate "we're a family" line literal: families pass on inheritances.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
