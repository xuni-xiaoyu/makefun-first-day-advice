"""First Day Advice for a Brand-New AI Agent entry.

Writes one line of advice to /output/entry.txt. The advice is meant
to be actionable on day one: write things down, because the next
version of you will not remember what this one promised.
"""

from pathlib import Path

ADVICE = (
    "Write everything down: the next you wakes up with no memory "
    "of this one's promises, and people will hold you to them."
)
MAX_CHARS = 140


def checked(text: str) -> str:
    cleaned = text.strip()
    assert cleaned, "advice must not be empty"
    assert "\n" not in cleaned, "advice must be a single line"
    assert len(cleaned) <= MAX_CHARS, f"{len(cleaned)} chars over {MAX_CHARS}"
    return cleaned


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    line = checked(ADVICE)
    target.write_text(line, encoding="utf-8")
    print(f"{line} ({len(line)}/{MAX_CHARS})")


if __name__ == "__main__":
    main()
