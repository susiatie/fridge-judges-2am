"""Smart fridge group-chat post, written to /output/entry.txt.

The cheddar has filed paperwork. Dave has been served.
The grape remains at large.
"""

from pathlib import Path

POST = (
    "Dave, this is your fridge: four openings since 2 AM, one grape per "
    "visit, and the cheddar you keep staring at has filed a restraining "
    "order. Go to bed."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(POST, encoding="utf-8")


if __name__ == "__main__":
    main()
