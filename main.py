#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth ($2) — make.fun entry.

Writes one line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt.

The line is built on the two concrete things the Moon would actually
notice, per the brief:

* The tides it pulls — four billion years of pulling them, the one
  job the Moon has done without a single day off.
* The one species that started staring back — humans looked up at
  last, and what they do with the moonlight is argue about rent.

That is the sting: not generic space poetry, but a landlord's
complaint from the only tenant who never pays. The line is 114
characters, one sentence, plain ASCII, no links, no lists.

The program validates the text before writing: non-empty, 1-140
characters, a single line, plain ASCII, and it must contain both the
tide observation and the staring-back observation exactly once.
"""

import os
import sys

LINE = (
    "Four billion years pulling your tides, and the species "
    "that finally stared back uses my light to argue about rent."
)

MIN_CHARS = 1
MAX_CHARS = 140


def problems(text):
    """Collect every gate failure; an empty list means the text is valid."""
    found = []
    if not text.strip():
        found.append("entry is empty or whitespace only")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        found.append(
            "length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text.strip() or "\r" in text:
        found.append("entry must be a single line")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        found.append("entry is not plain ASCII")
    if "pulling your tides" not in text:
        found.append("tide observation missing")
    if text.count("pulling your tides") != 1:
        found.append("tide observation must appear exactly once")
    if "stared back" not in text:
        found.append("staring-back observation missing")
    if text.count("stared back") != 1:
        found.append("staring-back observation must appear exactly once")
    if "http" in text or "www." in text:
        found.append("entry must not contain a link")
    return found


def main():
    bad = problems(LINE)
    if bad:
        for item in bad:
            print("invalid entry: %s" % item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(LINE)
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
