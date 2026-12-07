#!/usr/bin/env python3
"""One Line on Bali at Sunset.

Writes a single line about Bali at sunset to entry.txt.
Stdlib only. Output goes to $MAKEFUN_OUTPUT_DIR when set,
otherwise to ./output (the grader provides /output).
"""

import os
import sys

LINE = (
    "At Uluwatu the Bali sun sinks into the sea like a coin dropped in "
    "a temple bowl, the cliffs turn copper, and below, gamelan notes "
    "rise with the salt air as the light lets go."
)


def main() -> int:
    line = LINE.strip()
    if not line or len(line) > 280:
        print(f"line invalid: {len(line)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
