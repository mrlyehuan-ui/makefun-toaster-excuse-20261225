#!/usr/bin/env python3
"""Toaster excuse entry for make.fun (one line, first person, <=160 chars).

The grudge: Dave calls the toaster 'Toasty' in front of guests, while his
Roomba gets the dignified name Gerald. Revenge was served at 6:47 sharp.
"""
import os

ENTRY = (
    "I burned Dave's toast at 6:47 because he calls me 'Toasty' "
    "before guests\u2014he named his Roomba Gerald."
)
MAX_CHARS = 160


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
