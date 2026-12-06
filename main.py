#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single sharp sentence predicting Bitcoin in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The sentence is a fixed constant: no clock, no randomness, no network,
no input files, so every run writes byte-identical output.
Run with no arguments; exits 0.
"""

import os
import sys

LINE = (
    "In 2027, Bitcoin crosses $250,000 the week a central bank adds it "
    "to reserves \u2014 and gold, history\u2019s hard money, asks to be "
    "quoted in satoshis."
)


def main() -> int:
    if len(LINE) > 200 or not LINE.strip():
        print("entry line fails the 1-200 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
