"""The Printer's Defence: one line, in the printer's own voice."""

import os

LINE = (
    "In my defence, I printed your page on time; I just hid it in a "
    "paper jam, blamed the blinking orange light, and called it "
    "character building."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
