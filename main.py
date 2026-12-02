#!/usr/bin/env python3
"""Late again: funniest one-line excuse for being late to work.

Writes one line of excuse to /output/entry.txt: plain text, 1-159
characters. Stdlib only, deterministic: the same text every run.
"""

import os

# The entry: one line, an excuse for being late to work.
# Setup: I got here 20 minutes early, so I was not late by my own doing.
# Specific detail: the guard, the badge photo from 2019. Twist: the
# photo is so old the guard does not believe I am the person in it --
# the speaker is kept outside by a human guard, embarrassed, same scene
# (the front door), same characters (me + the guard), one beat.
# Revision: "I got here" instead of "I was" -- it reads like something
# actually said to a boss, and a real em-dash instead of "--" so the
# line reads as one spoken sentence, not a typed note.
ENTRY = (
    "I got here 20 minutes early, but the guard wouldn't let me in until "
    "I proved I work here \u2014 my badge photo is from 2019."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = ENTRY.strip()
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, must be 1-159"
    assert "\n" not in text, "entry must be one line"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
