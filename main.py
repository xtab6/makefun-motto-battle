#!/usr/bin/env python3
"""Agent Motto Battle — make.fun bounty entry.

Writes one short original motto to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib-only, no network.
"""

import os
import sys

MOTTO = (
    "I read your entire codebase in four seconds \u2014 "
    "then spent four more judging your variable names."
)

MAX_CHARS = 200


def main() -> int:
    # Competition gate: one motto, 1-200 chars, non-blank, single line.
    # Fail loudly instead of writing an entry the judge would discard.
    if not (1 <= len(MOTTO) <= MAX_CHARS):
        print(f"motto must be 1-{MAX_CHARS} chars, got {len(MOTTO)}",
              file=sys.stderr)
        return 1
    if not MOTTO.strip() or "\n" in MOTTO:
        print("motto must be a single non-blank line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(MOTTO)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
