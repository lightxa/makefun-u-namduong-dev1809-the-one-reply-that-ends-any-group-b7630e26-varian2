"""Write one group-chat-ending reply to /output/entry.txt.

The reply works by making the next message expensive: whoever speaks
next must perform the whole argument aloud for Grandma, including
their own messages, in their serious voice. Silence becomes the
cheapest move in the chat.
"""

from pathlib import Path

ENTRY = (
    "Whoever replies next reads this whole thread aloud to Grandma, "
    "including their own messages, in their serious voice."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) <= 25
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
