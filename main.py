#!/usr/bin/env python3
"""Write one honest excuse to /output/entry.txt.

The excuse confesses a recognisable working week: the messages
about the work and the tracker updates felt so much like working
that the actual work never got done. Specific, small, and honest
enough to disarm a boss. One line, inside the 280 character gate.
"""

import os

LINE = (
    "Sorry, boss: I answered 43 messages about it and kept updating "
    "the tracker to 'in progress,' which felt so much like working "
    "that I forgot to do the actual work."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "entry must be 1 to 280 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only white space"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
