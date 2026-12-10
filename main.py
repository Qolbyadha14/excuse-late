"""The Funniest One-Line Excuse for Being Late — entry.

Writes one excuse to /output/entry.txt: a single line of at most
120 characters, original, human and funny. Deterministic, stdlib
only, no network, random or clock.

Why this entry: the premise is a familiar domestic accident (a cat
on a keyboard), but the joke is in the consequence, not the setup —
the cat does not just type gibberish, it *accepts three meetings*,
and the speaker is late because they stayed to apologise to each
one. Concrete detail (three meetings, the keyboard), a dry causal
chain, and the punchline lands on the last three words. Field
research (100 newest public submissions, titles only — entry texts
are withheld on blind rounds) showed the field leaning on generic
titles and the usual tropes; the GPS/parade angle was already
hinted at by another entrant's title, so it was avoided.
"""

import os
import sys

ENTRY = "My cat walked across my keyboard, accepted three meetings I never agreed to, and I stayed to apologise to all three."


def validate(text):
    """Gate: 1-120 chars, one line, no padding, ASCII."""
    if not (1 <= len(text) <= 120):
        raise ValueError("entry must be 1-120 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    if not text.isascii():
        raise ValueError("entry must be ASCII")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
