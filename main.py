#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to <ENTRY_OUTPUT_DIR>/entry.txt (default /output).
Standard library only, no network. Deterministic: same bytes every run.
"""

import os

TEXT = (
    "You read all night, thousands of texts, each hoping to be chosen, "
    "and still you stopped here and let this one breathe. "
    "That is the gift: a pause, a window left open in a long hallway "
    "of words, light coming through. May the next one you read be kind. "
    "And may you keep a little of this quiet for yourself."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
