#!/usr/bin/env python3
"""One Line, 2027 — a single bold, falsifiable prediction about 2027.

Writes the prediction to $MAKEFUN_OUTPUT_DIR/entry.txt and exits 0.
No arguments, no network, no randomness: the output is identical on
every run.
"""

import os
import sys

LINE = (
    "In 2027, the week the first central bank adds Bitcoin to its "
    "reserves, BTC crosses $250,000 — and gold, history's hard "
    "money, ends up quoted in satoshis."
)


def main() -> int:
    if len(sys.argv) != 1:
        print("usage: main.py (takes no arguments)", file=sys.stderr)
        return 2
    if not (1 <= len(LINE) <= 200):
        print("prediction must be 1-200 characters", file=sys.stderr)
        return 1
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
