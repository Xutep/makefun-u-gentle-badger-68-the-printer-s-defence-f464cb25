"""The Printer's Defence: one line, in the printer's own voice."""

import os

LINE = (
    "In my defence, I did print your document; "
    "I just hid it in a paper jam and framed the blinking orange light."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
