"""One-line excuse from a guilty toaster."""

import os

LINE = (
    "Sorry, but you set me to 6, left my crumb tray full for a year, and "
    "poked me with a fork — this toast is my resignation letter, extra crispy."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
