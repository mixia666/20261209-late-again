#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late -- one sentence,
under 140 characters -- to /output/entry.txt.
"""

import os

EXCUSE = (
    "My smartwatch congratulated me on my morning run -- "
    "I was chasing the bus I just missed."
)


def main() -> None:
    line = EXCUSE.strip()
    assert line, "excuse must not be empty"
    assert "\n" not in line, "excuse must be a single line"
    assert line == line.strip(), "excuse must not have leading/trailing space"
    assert "  " not in line, "excuse must not contain double spaces"
    assert line[-1] in ".!?", "excuse must end with terminal punctuation"
    assert 1 <= len(line) <= 140, f"excuse is {len(line)} chars, must be 1-140"
    assert line.count(".") <= 1, "excuse must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"({len(line)} chars)")


if __name__ == "__main__":
    main()
