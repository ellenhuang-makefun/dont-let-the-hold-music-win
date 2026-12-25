"""One Percent, One Last Line: a dying phone's final line, built from small parts."""

import os
import sys

PARTS = [
    "47 ",
    "minutes ",
    "on ",
    "hold, ",
    "I'm ",
    "at ",
    "1%, ",
    "and ",
    "at ",
    "last ",
    "you're ",
    "caller ",
    "number ",
    "one. ",
    "Don't ",
    "let ",
    "the ",
    "hold ",
    "music ",
    "win.",
]


def entry_text() -> str:
    return "".join(PARTS)


def check(text: str) -> str:
    if not 1 <= len(text) <= 159:
        raise ValueError("entry must be 1 to 159 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")
    return text


def output_path() -> str:
    directory = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main() -> int:
    text = check(entry_text())
    data = text.encode("utf-8")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    with open(output_path(), "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
