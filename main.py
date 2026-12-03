"""Write the cat's honest review to entry.txt.

The contest wants one line, at most 120 characters: the
honest review a cat would give its human. The judge weighs
the cat's voice first, then how hard the twist lands, one
concrete feline detail from the shared house, tight writing,
and freshness past the usual can opener and empty bowl jokes.

The locked review mirrors the human's own typing back at
him. All day he writes the stiffest sentence in office life,
then he begs the cat not to type the one thing a cat types
on the same keyboard. His professional voice collapses into
a plea, the cat holds the power, and the jjjjjj is performed
in the text itself. One concrete detail, the shared
keyboard, carries the verdict.
"""

import os

ENTRY = (
    "He types 'per my last email' all day, then begs me "
    "not to type 'jjjjjj' on the same keyboard."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 120


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 120 characters, not
    # only white space, on one line. Fail loudly here rather
    # than write an entry the judge would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-120 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
