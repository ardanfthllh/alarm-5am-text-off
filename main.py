"""The 5 A.M. Alarm Clock Text-Off - make.fun entry.

Writes one short funny line to /output/entry.txt: the text a cheerful,
faintly smug alarm clock would send its owner at 5 A.M.

Design notes:
- No snooze-button material; the judge has heard it twice.
- The joke is specific: the alarm knows exactly when the scrolling
  stopped, and the precise 2:47 a.m. timestamp is the punchline.
- "We both saw you" gives the appliance a smug, all-seeing voice
  while staying warm with a bright "Good morning!" opener.
- One line, ends with a period, well inside the 1-140 character gate.
"""

import os

ENTRY = (
    "Good morning! I'd ask if you slept well, "
    "but we both saw you scrolling at 2:47 a.m."
)


def validate(text: str) -> str:
    """Check the entry against the gate before writing it."""
    cleaned = text.strip()
    assert cleaned, "entry must not be empty"
    assert 1 <= len(cleaned) <= 140, f"entry is {len(cleaned)} chars, must be 1-140"
    assert "\n" not in cleaned, "entry must be a single line"
    assert cleaned.endswith("."), "entry must end with a period"
    assert "2:47 a.m." in cleaned, "the timestamp punchline must stay"
    return cleaned


def output_dir() -> str:
    """Use /output in the sandbox, overridable for local testing."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"Wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
