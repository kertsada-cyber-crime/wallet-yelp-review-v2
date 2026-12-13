"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet writes a one-star Yelp review of its owner: one concrete
impulse buy, one unused subscription, and a punchline that flips the blame.
The entry is a single line, 1-199 characters, written to entry.txt.
"""

import os

LINE = (
    "\u2605 One star. He bought a $90 LED strip at 2 a.m., pays $14.99 a month "
    "for a gym he hasn't seen since spring, and still blames ME for being "
    "empty. Would not recommend this owner."
)


def main() -> None:
    # The gate is strict: exactly one line, 1-199 characters, no trailing
    # newline, so the file content must be the line itself and nothing else.
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must contain no newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
