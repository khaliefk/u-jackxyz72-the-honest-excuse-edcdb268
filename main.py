#!/usr/bin/env python3
"""The Honest Excuse: one line, written to /output/entry.txt.

The excuse confesses a recognisable working week. The messages
about the work and the tracker updates felt so much like working
that the actual work never got done. The number does the heavy
lifting: forty-three messages is specific enough to be believed
and large enough to be damning, while the tracker sitting at
'in progress' is the small, checkable detail a boss can verify
from their own screen. Nothing here blames a tool, a colleague,
or a surprise. The confession is the joke, and it disarms
because it is obviously true.

Gate: a single line of 1 to 280 characters, not only whitespace.
The program asserts the gate before writing, so a future edit
that breaks it fails loudly instead of shipping an illegal entry.
"""

import os

# The entry. Two clauses: the evidence first (messages answered,
# tracker updated), then the mechanism (it felt like working),
# then the admission the whole line exists to deliver.
LINE = (
    "Sorry, boss: I answered 43 messages about it and kept updating "
    "the tracker to 'in progress,' which felt so much like working "
    "that I forgot to do the actual work."
)


def check(line: str) -> str:
    # The gate, exactly as stated: one line, 1-280 characters,
    # and not only white space. Padding is rejected rather than
    # trimmed, because padding would waste characters the line
    # could have spent on a better excuse.
    assert 1 <= len(line) <= 280, "entry must be 1 to 280 characters"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not be padded"
    return line


def output_path() -> str:
    # The harness sets MAKEFUN_OUTPUT_DIR (or OUTPUT_DIR); a bare
    # local run falls back to /output so the same command works
    # in both places without flags.
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    line = check(LINE)
    with open(output_path(), "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
