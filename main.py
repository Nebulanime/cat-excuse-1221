"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

The gag: the cat never admits fault. Instead of denying the knock, it
reframes it as a promotion -- the object was not toppled, it was demoted
to the floor, which is exactly where everything beneath a cat belongs.
The deadpan corporate wording ("promoted") against the cat's open
contempt ("finally beneath me") is the whole joke, and it lands in one
breath.

This program is deterministic and uses only the Python standard library.
It writes exactly one line -- with no trailing newline -- to
``/output/entry.txt``.
"""

from pathlib import Path

ENTRY = "I didn't knock it over. I promoted it to the floor — finally beneath me."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_LENGTH = 280


def validate(text: str) -> str:
    """Return ``text`` if it is a valid one-line entry, else raise.

    A valid entry is non-empty, at most 280 characters, and exactly one
    line (no embedded newline or carriage-return characters).
    """
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry must be at most {MAX_LENGTH} characters")
    if len(text.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    return text


def main() -> None:
    """Validate the entry and write it, exactly as-is, to the output file."""
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
