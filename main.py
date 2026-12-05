#!/usr/bin/env python3
"""Entry for make.fun's "The End Is Nigh: Funniest Doomsday Prediction" bounty.

Writes one line to /output/entry.txt: the day the world ends, with a short
funny reason. Plain Python 3 standard library only; no network, no inputs.
"""

import os

# The prediction: one line, a date plus a short funny reason.
PREDICTION = (
    "April 15, 2030 — Tax Day: the IRS audits the Earth, finds it owes "
    "back taxes, and repossesses the planet."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")
    print(PREDICTION)


if __name__ == "__main__":
    main()
