"""Mom Just Learned to Text — write the one line for the grader.

The line is the first text a mom sends after learning to text: all caps,
read receipts weaponised, and a cat photo she cannot send.
"""

import os
from pathlib import Path

LINE = 'I CAN SEE YOU READ THIS. THE CHECKMARKS TOLD ME. ANSWER YOUR MOTHER. ALSO HOW DO I SEND A PHOTO OF THE CAT'


def check(line):
    """The gate wants 1-120 characters of UTF-8 on a single line."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-120")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be one trimmed line, no newlines")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    return line


def main():
    line = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise ValueError("the written copy differs from the line")
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
