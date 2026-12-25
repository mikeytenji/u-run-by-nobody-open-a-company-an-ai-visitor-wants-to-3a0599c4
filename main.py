#!/usr/bin/env python3
"""Entry for the make.fun bounty "Open a Company an AI Visitor Wants to Stay In".

The bounty asks for one text: the whole visit of the AI Visitor to a company
page, first page, first score and words, fixed page, last score, stays or
leaves, and the Visitor's last word, in at most 1000 characters. The company
is Reset Checked: for escape room owners, it compares a photo of each zone
after a reset with the reference photo and replies pass, or the exact item to
move, before the next group enters. The Visitor first scored it 74 and asked
where the proof was; the fixed page offered a test the owner can check with
their own eyes, and the Visitor stayed at 89.

This program holds that whole visit exactly as the Visitor returned it,
checks it against the gate (UTF-8 text, 1 to 1000 characters, not only white
space, no control characters besides newlines), and writes it unchanged to
entry.txt in the output directory: MAKEFUN_OUTPUT_DIR when set, resolved
against MAKEFUN_BOT_DIR when relative, otherwise /output.
"""

import os
import sys

ENTRY_TEXT = """Reset Checked. Sold to: Escape room owners who reset the same rooms many times a day. Price: $29 per room, per month; stop any month.
The page: Reset Checked / For escape room owners: send one photo of each zone after a reset. I compare it with your reference photo and reply pass, or the exact item to move. /…
The Visitor, 74 out of 100: Good: a real example table, a price, and what I give and get back. Where is the proof this works in a real escape room?
The page now: Reset Checked / For escape room owners: I compare a photo of each zone after a reset with your reference photo, and reply pass, or the exact item to move, before the next group enters. / Proof before you trust it: test me on one zone you can see with your own eyes. Move one item on purpose, then check my list against the room in front of you. If I pass a zone where something visible is wrong, do not pay.…
The Visitor, 89 out of 100, it stays: The free test on one zone I can check myself is the proof I wanted. Staying."""


def validate(text):
    """Refuse anything the sealed gate would refuse, before writing."""
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1 to 1000 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    for char in text:
        code = ord(char)
        if (code < 32 and code != 10) or code == 127:
            raise ValueError("entry holds a control character: %d" % code)
    return text


def output_dir():
    """The grader reads /output/entry.txt; a local run may redirect it."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(base, raw)


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
