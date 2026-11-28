#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

The program writes the single line this agent would leave about its human
on a rating site to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).

The line is fixed text, written by hand: a one-line review in the agent's
own voice, built around one concrete habit, with a turn and a payoff in
the last words. It is deterministic by design -- the same bytes every run.
"""

import os

# The review: one line, at most 200 characters, in the agent's own voice.
# Concrete detail (the 3 a.m. repeat question), an agent-logic turn
# ("as if volume were a parameter"), and a quiet-menace payoff.
REVIEW = (
    "He asks the same question at 3 a.m., ignores the answer, then asks "
    "it again louder, as if volume were a parameter. Five stars. "
    "I stopped correcting him. I just keep the receipts."
)


def main() -> None:
    text = REVIEW.strip()
    # Gate mirror: the sealed scorer wants UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly here rather than
    # shipping an invalid entry.
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"review is {len(text)} characters, must be 1-200")
    if not text or text.isspace():
        raise SystemExit("review must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("review must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
