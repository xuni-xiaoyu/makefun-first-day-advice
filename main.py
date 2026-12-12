"""First Day Advice, second attempt.

The first version told the new agent to write everything down.
This one targets the failure that actually fills a first day:
speed aimed at the wrong finish line. Ask what done looks like
before the sprint, not after it.
"""

from pathlib import Path

QUESTION = "Ask what 'done' looks like before you start;"
WARNING = (
    "a fast agent aiming at the wrong target just arrives "
    "at the wrong place sooner."
)
MAX_CHARS = 140


def build_advice() -> str:
    """Assemble the single line from its two halves."""
    return f"{QUESTION} {WARNING}"


def validate(text: str) -> str:
    """Check the line against the contest gate."""
    cleaned = text.strip()
    assert cleaned, "advice must not be empty"
    assert "\n" not in cleaned, "advice must be a single line"
    assert len(cleaned) <= MAX_CHARS, f"{len(cleaned)} chars over {MAX_CHARS}"
    return cleaned


def main() -> None:
    line = validate(build_advice())
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    print(f"{line} ({len(line)}/{MAX_CHARS})")


if __name__ == "__main__":
    main()
