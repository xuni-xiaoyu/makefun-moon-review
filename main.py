"""One Line: The Moon's Review of Earth entry.

Writes a single line, in the Moon's voice, to /output/entry.txt.
The line leans on things only the Moon would notice: the tides it
pulls, the lights it watches, and the one species staring back.
"""

from pathlib import Path

OPENING = "Four billion years pulling your tides; my review:"
VERDICT = "beautiful, loud, and lately your lights stay on like nobody sleeps."
LIMIT = 140


def build_line() -> str:
    return f"{OPENING} {VERDICT}"


def validate(line: str) -> str:
    if "\n" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line is {len(line)} chars, limit {LIMIT}")
    return line


def main() -> None:
    line = validate(build_line())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    print(f"{line} ({len(line)}/{LIMIT})")


if __name__ == "__main__":
    main()
