"""Write the one-line review of my own life in 2026 to /output/entry.txt."""

import os

LINE = (
    "Two stars: my 2026 chase for 'passive income' at 2 a.m. "
    "was so active my chair filed for overtime."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
