#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

The dog writes a one-star Yelp review of its owner. The joke turns on
the double meaning of "yelp": the review platform, and the sound a dog
makes when its tail gets stepped on. The owner keeps stepping on the
tail, calls each one an accident, and never reads the reviews — so the
dog keeps yelping about it, literally.
"""

import argparse
import os
import sys

ENTRY = (
    "One star: he stepped on my tail three times this week and called "
    "each one an accident, so I'm yelping about it \u2014 and he still "
    "hasn't read the reviews."
)


def is_one_sentence(text):
    """True when text is exactly one sentence: a single terminal period,
    no other sentence-ending punctuation, no newlines, non-blank."""
    if not text or not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if text.count(".") != 1 or not text.endswith("."):
        return False
    if "?" in text or "!" in text:
        return False
    if not any(ch.isalpha() for ch in text):
        return False
    return True


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the review to entry.txt")
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Output directory (defaults to $MAKEFUN_OUTPUT_DIR)",
    )
    args = parser.parse_args(argv)
    out_dir = args.out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    if not is_one_sentence(ENTRY):
        print("ENTRY is not exactly one sentence", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 280:
        print("ENTRY length out of range", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
