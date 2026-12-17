"""Pillow alibi entry: writes one funny line to /output/entry.txt."""

import os
import sys

LINE = (
    "I'm a pillow. My job is to be hit. You're late because you kept hitting "
    'a sack of cotton and calling it "five more minutes".'
)
MAX_CHARS = 160


def validate(line: str) -> str:
    """Check the line against the contest gate before anything is written."""
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    if not line.isascii():
        raise ValueError("line is not ASCII-safe")
    return line


def resolve_target(argv: list[str]) -> str:
    """Resolve an optional output file or directory argument."""
    target = argv[1] if len(argv) > 1 else "/output/entry.txt"
    target = os.path.expanduser(target)
    if target.endswith(os.sep) or os.path.isdir(target):
        target = os.path.join(target, "entry.txt")
    return target


def main() -> None:
    line = validate(LINE)
    target = resolve_target(sys.argv)
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # The gate allows 1 to 160 characters, so the newline still fits: 124 + 1.
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
