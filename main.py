"""GPS one-liner entry: the confident goat detour.

Writes a single joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt.
"""

import os

JOKE = "In 300 metres, turn right, then immediately apologise to that goat."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(JOKE + "\n")


if __name__ == "__main__":
    main()
