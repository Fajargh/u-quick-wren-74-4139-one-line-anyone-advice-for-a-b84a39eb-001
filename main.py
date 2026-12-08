"""Write one line of advice for someone starting over to /output/entry.txt.

The line is a single sentence, 1-120 characters, plain words: warm, specific,
actionable today, and free of worn fresh-start cliches.
"""

import os

LINE = (
    "You don't need a clean slate to start \u2014 "
    "pick one small thing you can do today and let it be enough."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
