#!/usr/bin/env python3
"""Cold-email subject line formula.

Formula plus filled example in under forty
words. What gets opened is a specific number
tied to the reader's own world, so the formula
forces three slots -- their metric, a peer
company, a timeframe -- and the example shows
a depot manager a loss they can picture.
"""

import os

LIMIT = 280  # gate cap for this bounty
FORMULA = (
    "Formula: [Your metric] at [peer company]: [number] in [timeframe].",
    "Example: Picking errors at Northgate Depot: down 31% in six weeks.",
)


def text():
    line = " ".join(FORMULA)
    assert len(line) <= LIMIT
    assert len(line.split()) < 40
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
