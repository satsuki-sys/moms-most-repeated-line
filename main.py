#!/usr/bin/env python3
"""make.fun entry: Your Mom's Most Repeated Line.

Writes one line -- the sentence mom has repeated ten thousand times --
to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "Eat first, the rice is getting cold, and call me the minute you're "
    "home -- your father's asleep on the couch again, waiting up for you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
