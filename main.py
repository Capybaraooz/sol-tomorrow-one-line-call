"""Emit a single, exact SOL/USD price call for tomorrow.

The call leans on positioning rather than a chart pattern: sellers who
faded the intraday high become forced buyers once price holds above it,
and thin offers between the high and the target let that covering flow
walk the book upward instead of being absorbed.
"""

import os

TARGET_USD = "64.80"
FADED_HIGH_USD = "63.27"
OFFER_BAND = "$63-$65"

LINE = (
    f"SOL/USD ends tomorrow at ${TARGET_USD}: shorts who sold today's "
    f"${FADED_HIGH_USD} high must buy back through thin {OFFER_BAND} offers, "
    "and their covering is the bid."
)

MAX_ENTRY_CHARS = 160


def validate(text: str) -> str:
    """Return the entry text, refusing anything the gate would reject."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry text must not be blank")
    if len(cleaned) > MAX_ENTRY_CHARS:
        raise ValueError(f"entry text is {len(cleaned)} chars, over the limit")
    if "\n" in cleaned:
        raise ValueError("entry text must stay on one line")
    if "$" not in cleaned or "tomorrow" not in cleaned:
        raise ValueError("entry text needs a price and the day it targets")
    return cleaned


def main() -> None:
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
