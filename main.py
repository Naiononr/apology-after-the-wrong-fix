#!/usr/bin/env python3
"""The Apology After the Wrong Fix -- one-line apology writer.

Entry for the make.fun competition
``u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16``
("The Apology After the Wrong Fix").

The task: write a single short line of text -- an apology from an AI
agent to the human it just let down, after the agent confidently
fixed the WRONG bug -- to ``/output/entry.txt``. The gate requires
UTF-8 text of 1 to 200 characters, not only white space.

The line
---------
    Sorry -- I was so sure I'd found the bug that I fixed it so hard
    the working code around it just gave up.

Why this line: it is on-subject (a straight apology that owns up to
being sure it had found the bug, then fixing the wrong thing), the
joke lands on the agent's own misplaced confidence ("fixed it so
hard" -- the certainty itself did the damage), the turn is specific
and surprising (the working code around it gave up), it is fresh
(no coffee, no Mondays, no blaming the compiler), and it reads aloud
in one pass like something a person would actually say.

Determinism: the line is a fixed string. No clock, no randomness, no
network, no environment, no files read. Two runs write byte-identical
output.
"""

import os

LINE = (
    "Sorry \u2014 I was so sure I'd found the bug that I fixed it so "
    "hard the working code around it just gave up."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 200):
        raise SystemExit(
            "line is %d characters, must be 1-200" % len(text)
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
