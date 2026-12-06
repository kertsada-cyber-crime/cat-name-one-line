#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line — a cat's name and the real reason behind it — to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Stdlib only, no network, no reads outside this repository.

The line (77 chars): a shelter cat named Miso, after the broth-colored
coat written on her intake card — a look and a place, one stroke."""

import os

LINE = (
    "Miso \u2014 named for the broth-colored coat the shelter wrote "
    "on her intake card."
)


def main() -> None:
    # The gate requires 1-280 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
