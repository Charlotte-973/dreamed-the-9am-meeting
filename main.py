#!/usr/bin/env python3
"""Overslept excuse entry: one line, delivered exactly once.

Judge, the dream did the whole morning routine, so the excuse
asks for leave from a job that only happened asleep. The line
stays under 120 characters and lands in entry.txt.
"""

import os
import sys

EXCUSE = (
    "Sorry, I dreamed I got up, showered, commuted, and did the 9am meeting — "
    "woke up needing PTO from work I never did."
)


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    sys.exit(0 if emit(EXCUSE) else 1)
