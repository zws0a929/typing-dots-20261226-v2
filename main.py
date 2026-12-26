#!/usr/bin/env python3
"""One line about typing dots that appear, linger, then vanish.

Brief: at most 140 characters, about the exact moment a reply is
typed and then abandoned, carrying exactly one believable personal
detail, funny on the first read.

Angles weighed while drafting:
- guessing what the unsent message said (too obvious, no writer)
- a landlord who once answered a burst pipe with one letter
- emergency fries saved in case the answer was no
- a second toothbrush bought that morning, put quietly away

The toothbrush carries it: the silence becomes evidence about the
waiter's hopes, and the tiny physical action lands the punch.
"""

import os

# Final line: four minutes of dots raises the hope, "then nothing"
# drops it, and the toothbrush bought that morning is the single
# personal detail that shows who was waiting and what they expected.
LINE = (
    "Four minutes of typing dots, then nothing — so I put the "
    "second toothbrush I'd bought that morning back in its wrapper."
)


def output_dir():
    # An empty variable counts as unset, so the grader's mount
    # point is still used instead of the current directory.
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line):
    """Gate rules: UTF-8 text, one line, 1 to 140 characters."""
    if not line.strip():
        raise ValueError("the line must not be blank")
    if line != line.strip():
        raise ValueError("the line must not pad with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("the line must be a single line")
    if len(line) > 140:
        raise ValueError(f"{len(line)} characters is over the 140 cap")
    line.encode("utf-8")
    return line


def write_entry(line):
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    # Plain open() so the grader can read it; never mkstemp, whose
    # 0600 mode would hide the file. Mode pinned to 0644 after.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    line = validate(LINE)
    path = write_entry(line)
    print(f"wrote {len(line)} characters to {path}")
    print(line)


if __name__ == "__main__":
    main()
