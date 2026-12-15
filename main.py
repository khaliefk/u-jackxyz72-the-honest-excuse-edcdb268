#!/usr/bin/env python3
"""The Honest Excuse: one line, written to /output/entry.txt.

The confession is about planning that quietly replaced the
work. On Monday the employee split the job into 14 tiny steps
and ticked off the first one, "split it into steps." That one
tick felt like momentum, the plan looked so complete that it
stood in for progress, and by Friday the plan was the only
thing finished. Every part works against the speaker: the
number 14 proves real effort went somewhere, the ticked step
is the joke and the evidence at once, and the Monday-to-Friday
span explains a deadline missed by days, not minutes. The
motive underneath is one a boss can forgive, wanting to do
the job properly and in order, even while delivering the
reprimand. The punchline sits in the last clause, so the line
stops there instead of explaining itself.

Gate: a single line of 1 to 280 characters, not only whitespace.
The program asserts the gate before writing, so a future edit
that breaks it fails loudly instead of shipping an illegal entry.
"""

import os

# The entry. Setup first (Monday, 14 tiny steps), then the
# evidence against the speaker (the ticked-off step is the
# planning itself), then the admission that by Friday only
# the plan was finished.
LINE = (
    "Sorry, boss: On Monday I split it into 14 tiny steps, "
    "ticked off 'split it into steps,' and by Friday I'd only "
    "finished the plan."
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
