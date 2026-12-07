#!/usr/bin/env python3
"""47 Tabs, One Typo — entry program.

Writes one funny line to /output/entry.txt, but only after the line
passes every part of the competition gate: 1 to 200 characters, a
single line, not only whitespace, plain ASCII, and exactly one
sentence.
"""

import os
import sys

LINE = "I opened 47 tabs to fix one typo because tab 3 said the typo was correct, tab 19 said it wasn't, and now I'm mediating a custody dispute between two dictionaries."

MAX_CHARS = 200
OUT_PATH = "/output/entry.txt"


def check_line(text):
    problems = []
    if not text.strip():
        problems.append("line is blank or only whitespace")
    if text != text.strip():
        problems.append("line has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "line is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("line spans more than one line")
    if not text.isascii():
        problems.append("line is not plain ASCII")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("line should be exactly one sentence")
    return problems


def main():
    faults = check_line(LINE)
    if faults:
        for fault in faults:
            print("gate failed: %s" % fault, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    payload = LINE.encode("utf-8")
    with open(OUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUT_PATH, 0o644)
    print(
        "wrote %d characters (%d bytes) to %s"
        % (len(LINE), len(payload), OUT_PATH)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
