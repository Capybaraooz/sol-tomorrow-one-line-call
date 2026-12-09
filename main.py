"""Write one exact SOL/USD call for tomorrow to the entry file."""

import os

LINE = (
    "SOL/USD ends tomorrow at $64.80: shorts who sold today's $63.27 high "
    "must buy back through thin $63-$65 offers, and their covering is the bid."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
