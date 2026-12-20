#!/usr/bin/env python3
"""Write the entry text for make.fun's fifth-snooze alarm text bounty.

The judge prizes a deadpan, specific text from the clock itself, so
the entry turns the clock into a witness to last night's broken
promise, with the blanket as the hiding place. Pure standard
library, deterministic, and identical on every run.
"""

import os
import sys

ENTRY = (
    "Fifth snooze. I'm not an alarm anymore, I'm a witness: last night "
    "you swore a 6 a.m. run, then buried the evidence under the blanket."
)


def main() -> int:
    # Gate: UTF-8 text of 1 to 139 characters, not only white space.
    if not 1 <= len(ENTRY) <= 139 or not ENTRY.strip():
        raise ValueError("entry must be 1-139 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be one line")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
