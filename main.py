#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single one-line complaint in a cat's voice to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The joke's mechanics: the human commits a small domestic crime —
moving the sofa and stealing the cat's sunbeam — so the cat takes
a petty, perfectly targeted revenge: sitting on the laptop. The
punchline lands on "every email you send is co-written by me",
turning the revenge into an ongoing, inescapable consequence.
One setup (the stolen sunbeam), one revenge (the laptop sit),
one kicker (the co-written emails) — a single sentence, one laugh.

Python 3.13, standard library only, deterministic, no network,
no model calls, no secrets.
"""

import os
import sys

ENTRY = (
    "You moved the sofa and stole my sunbeam, so now I sit on your "
    "laptop \u2014 every email you send is co-written by me."
)


def verify(entry: str) -> list[str]:
    """Check the entry against every competition gate.

    Returns a list of failure messages (empty means all gates pass):
    UTF-8 encodable, 1 to 140 characters, not only whitespace,
    a single line, and no accidental double spaces.
    """
    failures: list[str] = []
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        failures.append(f"not valid UTF-8: {exc}")
    if not (1 <= len(entry) <= 140):
        failures.append(f"{len(entry)} characters (gate is 1-140)")
    if not entry.strip():
        failures.append("entry is only whitespace")
    if "\n" in entry or "\r" in entry:
        failures.append("entry is not a single line")
    if "  " in entry:
        failures.append("entry contains a double space")
    return failures


def main() -> int:
    failures = verify(ENTRY)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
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
