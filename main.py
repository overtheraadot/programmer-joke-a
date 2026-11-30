#!/usr/bin/env python3
"""Off by One, Twice — make.fun entry for "The One-Liner Room: Funniest Programmer Joke".

Writes a single one-line programmer joke (debugging / off-by-one) to
/output/entry.txt. Deterministic, no network, no secrets, self-contained.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. This program verifies those limits
before writing, and re-reads the file after writing to confirm them.
"""

import os
import sys

JOKE = (
    "After six hours of debugging I found the off-by-one error \u2014 "
    "then fixed it twice, because the first fix was also off by one."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> int:
    # Self-verify the gate limits before writing.
    if not JOKE or not JOKE.strip():
        print("error: joke is empty or only whitespace", file=sys.stderr)
        return 1
    if len(JOKE) != len(JOKE.encode("utf-8").decode("utf-8")):
        print("error: joke is not valid UTF-8 text", file=sys.stderr)
        return 1
    if len(JOKE) > MAX_CHARS:
        print(
            f"error: joke is {len(JOKE)} characters, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    if "\n" in JOKE or "\r" in JOKE:
        print("error: joke must be a single line", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)

    # Re-read and confirm what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == JOKE, "written output differs from the joke"
    assert 1 <= len(written) <= MAX_CHARS
    assert written.strip()
    print(f"Wrote {OUTPUT_PATH} ({len(written)} characters):")
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
