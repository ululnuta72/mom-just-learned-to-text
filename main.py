"""A mom's very first text message, in one line.

She has just discovered read receipts, and she is using them
the way only a mother can: as evidence. The caps lock is not
anger, exactly. The cat photo, however, is still beyond her.
"""

import os
from pathlib import Path

MESSAGE = (
    "I CAN SEE YOU READ THIS. THE CHECKMARKS TOLD ME. "
    "ANSWER YOUR MOTHER. ALSO HOW DO I SEND A PHOTO OF THE CAT"
)

MAX_CHARS = 120


def validate(text):
    """Reject anything the gate would reject, before writing."""
    if not text or text != text.strip():
        raise ValueError("message must be non-empty and trimmed")
    if "\n" in text or "\r" in text:
        raise ValueError("message must fit on one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"message is {len(text)} chars, cap is {MAX_CHARS}")
    if "  " in text:
        raise ValueError("message must not contain double spaces")
    if not text.isascii():
        raise ValueError("message should stay plain ASCII")
    return text


def output_path():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    text = validate(MESSAGE)
    target = output_path()
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("written message differs from the original")
    print(f"message saved to {target} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
