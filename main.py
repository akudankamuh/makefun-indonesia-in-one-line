#!/usr/bin/env python3
"""Indonesia in One Line — print the entry line exactly as written.

Reads line.txt next to this script, validates it (one line, <= 280 chars),
prints it verbatim to stdout, and mirrors it to $MAKEFUN_OUTPUT_DIR/line.txt
when the grader sets that variable. Python 3 stdlib only, no network.
Deterministic: same input, same output, exit 0.
"""

import os
import sys

MAX_CHARS = 280


def load_line():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "line.txt")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    # Tolerate a trailing newline in the file, but nothing else: the entry
    # is one line, so any interior newline means the file was corrupted.
    return text.rstrip("\n")


def main():
    line = load_line()
    if not line or "\n" in line:
        print("error: line.txt must contain exactly one line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: line is {len(line)} chars, limit is {MAX_CHARS}",
              file=sys.stderr)
        return 1
    sys.stdout.write(line + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "line.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
