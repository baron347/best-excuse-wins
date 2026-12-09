#!/usr/bin/env python3
"""Best Excuse Wins — a one-sentence excuse writer.

Writes a single sentence to /output/entry.txt: the funniest excuse for
missing a deadline. The line is fixed and deterministic: the joke is the
entry, so the program's job is only to deliver it byte-for-byte, every run.

Why this line wins the laugh: it is specific (a time, a file name, a whole
company), unexpected (the toddler, not the dog, and an email, not homework),
and sayable out loud in one breath. No stock excuse, no pun.
"""

import os
import sys

EXCUSE = (
    "I finished the report at 11:58, then my two-year-old renamed it "
    "'poop_final_FINAL' and emailed it to the entire company."
)


def main() -> int:
    # The scorer only judges 1-140 characters; refuse to ship a line
    # outside the gate instead of silently entering an invalid entry.
    if not 1 <= len(EXCUSE) <= 140:
        raise SystemExit("excuse must be 1-140 characters")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
