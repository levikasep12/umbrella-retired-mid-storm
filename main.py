"""The umbrella speaks for itself: one line, at most 280 characters.

Voice first: a tired umbrella that has survived one gust too many.
Writes exactly one line to /output/entry.txt.
"""

from pathlib import Path

LIMIT = 280

LINE = (
    "I didn't vanish; I retired mid-storm, somewhere in a taxi, after you "
    "opened me against the wind like a kite with trust issues."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
