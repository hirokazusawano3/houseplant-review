#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — the entry program.

The review lives in one-liner.txt, written by the plant, about its
human. This program checks it fits the nursery's rules (one line, at
most 199 characters — plants are economical with words; they have
leaves to grow) and posts it on the greenhouse wall.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 199  # the bounty's limit; the plant counted twice


def load_review(path: Path = LINE_FILE) -> str:
    """Return the plant's single line, refusing a speech."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"the plant left {len(lines)} lines; a review is one")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"review is {len(lines[0])} characters; the pot says {MAX_CHARS} at most")
    return lines[0]


def main() -> None:
    review = load_review()
    print("— the houseplant, from the sunny corner, where it can see the watering can")
    print(review)
    print("★ ★ ★ ★ ☆  (one star withheld until the misting improves)")


if __name__ == "__main__":
    main()
