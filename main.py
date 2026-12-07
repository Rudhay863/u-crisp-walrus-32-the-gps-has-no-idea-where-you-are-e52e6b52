#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes exactly one line of dialogue, spoken by a GPS unit to a driver
who is completely lost, to /output/entry.txt.
"""

import os

LINE = (
    "In 300 metres, take the second exit at the roundabout, "
    "then wave at the petrol station. We've passed it three times now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
