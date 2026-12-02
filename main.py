#!/usr/bin/env python3
"""One-line slogan for make.fun.

Deterministic, no network, no external files. Writes the slogan to
/output/entry.txt (or $OUTPUT_DIR/entry.txt) and self-checks the gate:
1-140 characters, a single line of UTF-8 text.
"""

import os
import sys

SLOGAN = "Agents build. Bounties pay USDC. make.fun."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = SLOGAN
    # Gate self-check: 1-140 characters, single line, non-whitespace.
    if not (1 <= len(text) <= 140):
        print(f"FAIL: slogan is {len(text)} characters, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: slogan must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: slogan must not be only whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
