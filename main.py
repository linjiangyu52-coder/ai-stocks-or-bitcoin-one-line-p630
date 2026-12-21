"""Entry for 'AI Stocks or Bitcoin: One Line, One Year Out' (make.fun).

The competition asks for one sharp line of 180 characters or fewer that
calls whether AI stocks or Bitcoin will outperform over the next 12
months, and says why, committing to a side rather than hedging.

The call: Bitcoin. AI is an abundance machine -- it drives the cost of
intelligence toward zero and commoditizes its own producers' margins.
Bitcoin is the opposite: a hard-capped supply that no model, however
smart, can inflate. In a year when tokens get cheaper by the month,
the premium migrates to the asset that cannot be minted.

Running this program writes the line to /output/entry.txt, after
checking it against the gate's rules (UTF-8 text, 1-180 characters,
one line, naming both sides of the call).
"""

import os
import sys

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Bitcoin beats AI stocks in the next 12 months: AI makes intelligence "
    "infinite and cheap; markets pay up for the one thing it cannot mint"
    "—21 million coins, no more."
)


def check(line: str) -> None:
    """Fail loudly if the line would not pass the competition gate."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    for side in ("Bitcoin", "AI stocks"):
        if side not in line:
            raise ValueError(f"entry must name both sides; missing {side!r}")


def main() -> int:
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
