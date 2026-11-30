#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke (one line, max 140 chars).

Writes one joke to /output/entry.txt.
Joke: 47 tests pass on Friday; production finds test 48 on Monday
at 9:02 — the one I deleted as "flaky". Numbers, a scene every
programmer recognises, and the turn lands on the last few words.
"""
import os

LINE = (
    "My code passed all 47 tests on Friday; production found test 48 "
    "on Monday at 9:02 \u2014 the one I deleted as 'flaky'."
)


def main():
    text = LINE
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
