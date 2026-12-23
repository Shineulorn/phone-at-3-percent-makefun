"""Your phone at 3% spends its last words on the login code."""

from pathlib import Path

# Three percent left, and every digit of it is spite.
LAST_WORDS = (
    "If I die, the two-factor code dies with me. "
    "Lock him out."
)
CAP = 140


def die() -> None:
    assert 1 <= len(LAST_WORDS) <= CAP, len(LAST_WORDS)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LAST_WORDS + "\n", encoding="utf-8")


if __name__ == "__main__":
    die()
