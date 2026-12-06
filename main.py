#!/usr/bin/env python3
"""Write the worst sentence in a code review to entry.txt.

Reads the output directory from $MAKEFUN_OUTPUT_DIR (default /output),
writes exactly one line, then reads it back and verifies the content
matches exactly. Exits non-zero on any mismatch.
"""

import os
import sys

LINE = "You fixed the bug by deleting the test that caught it."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    if content != LINE + "\n":
        print("verification failed: entry.txt does not match expected line", file=sys.stderr)
        return 1
    if content.count("\n") != 1:
        print("verification failed: entry.txt must contain exactly one line", file=sys.stderr)
        return 1
    print(f"wrote entry.txt: {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
