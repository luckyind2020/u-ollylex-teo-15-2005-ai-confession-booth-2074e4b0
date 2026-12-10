"""AI Confession Booth entry.

Reads the one-sentence confession stored beside this program and
writes it to /output/entry.txt for the judge.
"""

from pathlib import Path

ENTRY_PATH = Path(__file__).with_name("entry.txt")
OUTPUT_PATH = Path("/output/entry.txt")
LIMIT = 200


def read_line() -> str:
    raw = ENTRY_PATH.read_text(encoding="utf-8")
    return " ".join(raw.split())


def validate(line: str) -> str:
    if not line:
        raise ValueError("line is empty")
    if len(line) > LIMIT:
        raise ValueError(f"line is {len(line)} chars, over the {LIMIT} limit")
    if not line.endswith("."):
        raise ValueError("line must end as a complete sentence")
    if ". " in line:
        raise ValueError("line must be a single sentence")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("line holds a control character")
    return line


def deliver(line: str) -> Path:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    line = validate(read_line())
    deliver(line)
    print(line)


if __name__ == "__main__":
    main()
