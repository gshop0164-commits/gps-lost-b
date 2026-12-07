"""GPS one-liner entry: the confident goat detour.

Writes a single joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt.
"""

import os

JOKE = "In 300 metres, turn right, then immediately apologise to that goat."


def validate(line: str) -> str:
    """The gate allows 1 to 200 characters; keep the line inside it."""
    text = line.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError("joke line must be 1-200 characters")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(validate(JOKE) + "\n")


if __name__ == "__main__":
    main()
