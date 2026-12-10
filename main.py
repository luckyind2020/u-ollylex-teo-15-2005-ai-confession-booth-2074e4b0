"""Confession booth: emit exactly one guarded sentence.

The sentence lives in a sibling text file so the wording can be
reviewed on its own; this module only checks the gate rules and
copies the surviving line to the judge's output path.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_FILE = HERE / "entry.txt"
DESTINATION = Path("/output") / "entry.txt"
MAX_CHARS = 200
MIN_CHARS = 1


def collapse_whitespace(text: str) -> str:
    pieces = text.replace("\t", " ").split()
    return " ".join(pieces).strip()


def load_confession() -> str:
    contents = SOURCE_FILE.read_text(encoding="utf-8")
    return collapse_whitespace(contents)


def check_gate(sentence: str) -> str:
    size = len(sentence)
    if size < MIN_CHARS:
        raise ValueError("confession is blank")
    if size > MAX_CHARS:
        raise ValueError(f"confession runs {size} chars, past {MAX_CHARS}")
    terminal = sentence[-1]
    if terminal not in ".!?":
        raise ValueError("confession lacks closing punctuation")
    body = sentence[:-1]
    for mark in (". ", "! ", "? "):
        if mark in body:
            raise ValueError("confession must stay one sentence")
    for char in sentence:
        if ord(char) < 32:
            raise ValueError("confession contains a control byte")
    return sentence


def write_output(sentence: str) -> Path:
    folder = DESTINATION.parent
    folder.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(sentence, encoding="utf-8")
    return DESTINATION


def main() -> None:
    confession = check_gate(load_confession())
    write_output(confession)
    print(confession)


if __name__ == "__main__":
    main()
