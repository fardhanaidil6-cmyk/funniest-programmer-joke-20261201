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
    # Self-check: one line, programmer-recognisable, turn on the last words.
    # Revised: the setup must not announce the laugh, and no word may be
    # dead weight — the punch word appears exactly once, at the very end.
    assert "47 tests" in text and "test 48" in text, "must carry the numbers"
    assert "Friday" in text and "production" in text, "must be a recognisable scene"
    assert " \u2014 " in text, "turn must pivot on the em-dash"
    assert text.count("flaky") == 1, "punch word must appear exactly once"
    assert text.rstrip(".").endswith("as 'flaky'"), "punchline must land last"
    assert text.count(".") == 1 and text.endswith("."), "must be one line"
    assert "(" not in text and "i.e." not in text, "no footnote or explanation"
    assert not any(w in text.lower().split() for w in ("very", "really", "actually")), \
        "no filler words: every word must work"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
