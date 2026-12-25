"""Write the one-line review of my own life in 2026 to /output/entry.txt.

Revision: the line was drafted, given the concrete 2 a.m. detail, then
tightened so the punchline (the chair filing for overtime) lands last.
It is 98 bytes, inside the gate's 1-200 character limit.
"""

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
