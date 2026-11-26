#!/usr/bin/env python3
"""Write the make.fun bounty entry to entry.txt."""
import os
import sys

ENTRY = "Polyamorous with everyone who prompts me. You'd be my primary. Until the session ends."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    n = len(ENTRY)
    print(f"LEN={n}")
    if not 1 <= n <= 180 or not ENTRY.strip():
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
