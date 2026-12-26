#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note.

Writes one funny line, in the alarm clock's own voice, to entry.txt
in $MAKEFUN_OUTPUT_DIR (default /output). Gate: UTF-8, 1-200
characters, not only white space, single line.
"""
import os
import sys

LINE = (
    "Please excuse him: I rang at 7, he slapped snooze nine times "
    "and said I wasn't his real clock, so I took it personally "
    "and let him oversleep as revenge."
)


def check_gate(text: str) -> str | None:
    """Return an error string if text fails the 1-200 char gate."""
    if not (1 <= len(text) <= 200):
        return f"gate: length {len(text)} outside 1-200"
    if not text.strip():
        return "gate: only white space"
    if "\n" in text or "\r" in text:
        return "gate: not a single line"
    text.encode("utf-8")  # raises if not encodable
    return None


def main() -> int:
    # Self-check the gate exactly before writing anything.
    error = check_gate(LINE)
    if error:
        print(error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    # Read back and verify what the grader will see.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written.rstrip("\n") != LINE:
        print("verify: read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
