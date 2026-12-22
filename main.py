#!/usr/bin/env python3
"""Funniest One-Line Excuse for Forgetting to Reply — make.fun entry.

Gate: write ONE English line (1-200 characters) to /output/entry.txt.
Judging is pairwise: the funniest excuse for forgetting to reply to a
text wins. Specific, believable, with a turn; every word earns its place.

Comedy notebook — rejected candidates:
  * "Sorry, my phone died." — the oldest cliche in the book; no turn.
  * "I saw it and forgot." — honest, but that is a confession, not a joke.
  * "I replied in my head." — a real phenomenon, but on its own it is
    now a cliche too; it needs a second beat to become funny.
  * "I was waiting for a better version of me to answer." — cute, but
    abstract; nothing actually happens in it.
  * "Your text arrived during my daily three-hour staring-at-the-wall
    session." — specific, but the narrator is just odd, not caught out.

The winning structure keeps the familiar "replied in my head" setup and
adds the turn the cliche lacks: the narrator then spent days annoyed
that the other person had not answered the imaginary text. Both people
were waiting — on the narrator. The phone-checking detail makes the
annoyance visible and believable instead of merely stated.

Revision notes:
  v1: First full draft of the winning structure, ending "...then
      realized we were both waiting on me", with basic length and
      single-line validation only.
  v2: Tightened the line — "then realized" became "before realizing",
      so the annoyance runs uninterrupted into the punchline, which
      stays last with nothing explaining it afterwards. "Every hour"
      kept: the obsessive phone-checking is the specific, believable
      detail that sells three days of misplaced annoyance.
  v3: Hardened validation (tabs, control/invisible characters,
      leading/trailing and doubled spaces all rejected) and made the
      program read /output/entry.txt back and verify it matches the
      intended line exactly before reporting success.
"""

import unicodedata
from pathlib import Path

LINE = (
    "I replied in my head, spent three days checking my phone every hour, "
    "annoyed you hadn't answered it, before realizing we were both waiting on me."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Raise ValueError unless `line` satisfies the one-line gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing spaces")
    if "  " in line:
        raise ValueError("line must not contain doubled spaces")
    for char in line:
        category = unicodedata.category(char)
        if char == "\t" or category.startswith("C") or category == "Zl" or category == "Zp":
            raise ValueError(f"line contains a forbidden character: U+{ord(char):04X}")
    if len(line.split()) < 3:
        raise ValueError("line must contain at least three words")


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError(f"read-back mismatch: {written!r}")
    validate(written.rstrip("\n"))
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
