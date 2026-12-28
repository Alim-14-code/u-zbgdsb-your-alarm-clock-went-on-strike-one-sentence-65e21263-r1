#!/usr/bin/env python3
"""Write the alarm clock excuse entry to /output/entry.txt."""

import os

ENTRY = "You started calling me the backup once your phone took the 6:45 shift, so I struck — let the favorite take the snooze slaps."


def get_output_dir():
    """Return output dir from MAKEFUN_OUTPUT_DIR env or default ./output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def write_entry(output_dir="output"):
    """Write entry.txt and return its path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w") as f:
        f.write(ENTRY + "\n")
    return path


def verify_entry(path):
    """Validate shape: exactly 1 line, 124 chars; print details."""
    with open(path) as f:
        content = f.read()
    lines = content.splitlines()
    char_count = len(lines[0])  # excl newline
    assert len(lines) == 1, f"expected 1 line, got {len(lines)}"
    assert char_count == 124, f"expected 124 chars, got {char_count}"
    print(f"{char_count} chars, {len(lines)} line(s)")
    print(f"Content: {ENTRY}")


if __name__ == "__main__":
    path = write_entry(get_output_dir())
    verify_entry(path)
