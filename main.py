"""Last Words at One Percent — entrypoint.

Writes the phone battery's last words at 1% to /output/entry.txt.
Gate: UTF-8 text, 1-200 chars, not only whitespace, single line.
"""

import os

LINE = "I'm not dying. I'm just done carrying your 3 a.m. scrolling."


def validate(text):
    """Mirror the sealed gate: UTF-8, 1-200 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    return True


def verify_written(path, expected):
    """Read the entry back and confirm it is byte-identical to the line."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != expected:
        raise ValueError("read-back mismatch: file differs from the line")
    return written


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_written("/output/entry.txt", LINE)
    print("wrote %d chars, read-back verified" % len(LINE))


if __name__ == "__main__":
    main()
