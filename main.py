"""Entry for the make.fun text bounty: the alarm clock's own excuse.

Writes the line to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR,
default /output). One English line, at most 200 characters, in the clock's
voice, as the brief asks: it rang nine times; the relationship failed first.
"""
import os
from pathlib import Path

TEXT = "You snoozed me nine times, buried me under a pillow, then woke up shocked — I rang; I just stopped believing in us."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
