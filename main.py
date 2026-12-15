#!/usr/bin/env python3
"""Appropriate Caution — one technically true excuse for being late.

Writes exactly one line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), per the bounty gate:
UTF-8 text of 1 to 180 characters, not only white space.

The claim the line rests on is literal history: "deadline" began as a
line drawn around a prison camp, and a prisoner who crossed it could
be shot. The speaker is not inventing a delay; they are pleading that
a word with that past deserves to be approached carefully.
"""

import os
import re

EXCUSE = (
    "Sorry I'm late — a deadline was originally a line prisoners got "
    "shot for crossing, so I approached this one with appropriate caution."
)


def check(text: str) -> None:
    """Fail loudly rather than submit an invalid line.

    Gate: 1-180 characters, not only white space. Judge brief: one line
    resting on one claim, so also enforce a single line and a single
    sentence, counting sentence-ending punctuation only when followed
    by whitespace or end-of-text (a domain or abbreviation in the text
    must never inflate the count).
    """
    assert 1 <= len(text) <= 180, f"length {len(text)} outside 1..180"
    assert text.strip(), "excuse must not be blank"
    assert "\n" not in text and "\r" not in text, "excuse must be one line"
    sentences = len(re.findall(r"[.!?](?:\s|$)", text))
    assert sentences == 1, f"expected exactly 1 sentence, found {sentences}"


def main() -> None:
    check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    # Read back what actually landed on disk, re-validate it, and make
    # sure it is byte-for-byte the line that was checked above.
    with open(path, encoding="utf-8") as fh:
        landed = fh.read().strip()
    check(landed)
    assert landed == EXCUSE, "written line differs from the checked line"


if __name__ == "__main__":
    main()
