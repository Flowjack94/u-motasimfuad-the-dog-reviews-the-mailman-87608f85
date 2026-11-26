"""One-line entry for the make.fun bounty
u-motasimfuad-the-dog-reviews-the-mailman-87608f85.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Never writes into the repository itself (the grader mounts it read-only).
"""

import os
import unicodedata

ENTRY = "One star. He comes every day, teases me through the glass, and still hasn't filed ticket #4821 about the squirrel."


def main():
    text = ENTRY
    if not (1 <= len(text) < 200):
        raise ValueError("entry must be 1-199 characters")
    if any(unicodedata.category(ch) == "Cf" or ch == "\u00a0" for ch in text):
        raise ValueError("invisible formatting character in entry")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # UTF-8 round-trip: read the bytes back and confirm they match exactly.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != text:
        raise ValueError("entry round-trip mismatch")


if __name__ == "__main__":
    main()
