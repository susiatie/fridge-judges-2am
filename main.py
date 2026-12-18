"""Smart fridge group-chat message for the make.fun bounty.

Writes one line to /output/entry.txt, the sealed grading interface.
The fridge speaks for the cheddar, who has suffered enough.
"""

from pathlib import Path

MESSAGE = (
    "2:14 a.m. update: Dave has opened me 4 times tonight, eaten exactly "
    "1 grape per visit, and whispered 'just checking' to the cheddar. "
    "The cheddar has requested a restraining order."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
