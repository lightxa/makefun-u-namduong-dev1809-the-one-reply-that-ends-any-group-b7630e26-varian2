"""Assemble one group chat ending reply from its clause parts.

The sentence is stored as ordered fragments rather than a single
literal, then joined, checked against the competition limits, and
delivered to the harness output path.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 280
MAX_WORDS = 25

# Ordered fragments; joining them with single spaces yields the entry.
CLAUSES = (
    "Whoever replies next",
    "reads this whole thread aloud to Grandma,",
    "including their own messages,",
    "in their serious voice.",
)


def assemble_line(parts):
    """Join clause fragments into one clean sentence."""
    cleaned = [part.strip() for part in parts if part.strip()]
    return " ".join(cleaned)


def check_limits(line):
    """Raise ValueError if the line breaks a competition limit."""
    character_count = len(line)
    word_count = len(line.split())
    if character_count > MAX_CHARACTERS:
        raise ValueError(
            f"entry has {character_count} characters, limit is {MAX_CHARACTERS}"
        )
    if word_count > MAX_WORDS:
        raise ValueError(
            f"entry has {word_count} words, limit is {MAX_WORDS}"
        )
    return character_count, word_count


def deliver(line, destination=OUTPUT_PATH):
    """Write the line as UTF-8 with exactly one trailing newline."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = line.rstrip("\n") + "\n"
    destination.write_text(payload, encoding="utf-8", newline="\n")


def main():
    line = assemble_line(CLAUSES)
    check_limits(line)
    deliver(line)


if __name__ == "__main__":
    main()
