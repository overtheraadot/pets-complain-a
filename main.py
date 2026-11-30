#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single one-line complaint in a cat's voice to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13, standard library only, deterministic, no network,
no model calls, no secrets.
"""

import os
import sys

ENTRY = (
    "You moved the sofa and stole my sunbeam, so now I sit on your "
    "laptop \u2014 every email you send is co-written by me."
)


def main() -> int:
    # Gate self-check: UTF-8 text, 1 to 140 characters, not only
    # whitespace, single line.
    if not (1 <= len(ENTRY) <= 140):
        print(f"gate failed: {len(ENTRY)} characters", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"gate failed: not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {out_path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
