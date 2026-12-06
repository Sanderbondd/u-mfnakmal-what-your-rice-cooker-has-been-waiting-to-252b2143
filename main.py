#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say - make.fun entry.

Writes the rice cooker's one line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
"""

import os

LINE = (
    "Nine years on this counter, and you still lift the lid to check on me "
    "\u2014 then wonder why the rice is always crunchy."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-140")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
