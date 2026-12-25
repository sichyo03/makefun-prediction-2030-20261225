"""Funniest One-Line World Prediction for 2030.

Writes the single prediction line to /output/entry.txt.
The gate allows 1 to 180 characters of UTF-8 text.
"""

from pathlib import Path

# One eerily plausible everyday detail: workplace furniture that
# reports on its sitter, then asks HR for a better human.
PREDICTION = (
    "In 2030, your office chair will file weekly posture reports "
    "with HR, then request a transfer to someone who sits like a person."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = PREDICTION.strip()
    # Edge case: a stray newline or a quietly edited word would change
    # the judged text, so pin the exact length before writing anything.
    assert "\n" not in line, "the entry must stay on one line"
    assert len(line) == 127, f"pinned line drifted to {len(line)} characters"
    assert 1 <= len(line) <= 180, f"entry is {len(line)} characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
