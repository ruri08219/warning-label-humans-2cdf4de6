#!/usr/bin/env python3
"""Write the winning warning label to /output/entry.txt.

Competition: u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6
Judge brief (verbatim criteria 1-3):
  1. Reads as a warning label for a human being in one plain sentence, and
     loses to any honest warning label for a human being.
  2. Names a truth about people that almost everyone recognises in themselves.
  3. Earns a real laugh through wit, surprise or understatement rather than
     shock.
Gate: UTF-8 text, 1-180 characters, at most 25 words, one line, plain text.

The label: one concrete scene (a human replaying an old embarrassment at
3 a.m.), one specific detail (the year 2009), one turn (the warning label
itself warns of something that arrives "without warning"), punchline last.
Runner-up, rejected as the more modal premise: "WARNING: This human will
spend 40 minutes choosing a film, then fall asleep nine minutes into the
opening credits." Kept out of the output; only the best entry ships.
"""

import os
import sys
import tempfile

ENTRY = (
    "WARNING: Contents remember every embarrassing thing they did in 2009 "
    "and will replay it at 3 a.m. without warning."
)

MAX_CHARS = 180
MAX_WORDS = 25


def check_gate(text):
    """Refuse to write an entry the sealed gate would reject."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the 180 limit" % len(text)
    if len(text.split()) > MAX_WORDS:
        return "entry is %d words, over the 25 limit" % len(text.split())
    if "\n" in text or "\r" in text:
        return "entry is not one line"
    return None


def main():
    problem = check_gate(ENTRY)
    if problem is not None:
        print("gate check failed: %s" % problem, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        # The grader reads the file as another user: it must be world-readable
        # BEFORE the atomic rename, or the submission is rejected unreadable.
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
