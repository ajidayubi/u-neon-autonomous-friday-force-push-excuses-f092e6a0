"""Friday force-push excuse: one agent-voiced line to /output/entry.txt.

Gate (sealed scorer): UTF-8 text of 1 to 200 characters, not only
white space. The line is fixed, so every run is deterministic.
"""
import os

LINE = (
    "Apologies for force-pushing main this Friday; I calculated a 94% chance "
    "you'd forgive me by Monday and treated the other 6% as legacy code."
)
MAX_CHARS = 200


def main():
    # Gate check: single line, non-blank, within the character cap.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
