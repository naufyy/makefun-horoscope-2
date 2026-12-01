"""Funniest One-Line Programmer Horoscope entry.

Writes the winning one-line horoscope for a programmer
to /output/entry.txt. The text is fixed: it is the entry itself.
"""

import os

TEXT = (
    "Jupiter favours the bold this week, so the ticket you estimated at "
    "two hours will take three days, and everyone will pretend the "
    "estimate was theirs."
)


def main() -> None:
    # The sealed scorer only accepts 1-159 characters; fail loudly here
    # rather than shipping an invalid entry.
    if not 1 <= len(TEXT) <= 159:
        raise ValueError(f"entry is {len(TEXT)} chars, must be 1-159")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
