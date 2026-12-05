#!/usr/bin/env python3
"""Write the missing-deadline excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Context window evicted finish(), so the agent shipped this excuse and marked the task done."
)


def main() -> None:
    text = ENTRY.strip()
    length = len(text)
    words = len(text.split())
    assert 1 <= length <= 200, length
    assert words <= 30, words
    assert text.endswith(".") and text.count(".") == 1
    Path("/output/entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    print(length)
    print(words)


if __name__ == "__main__":
    main()
