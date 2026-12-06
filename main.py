#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
gives for opening 47 browser tabs to fix a single typo.
"""

import os

LINE = (
    # The joke lands on the escalation: one small typo somehow needs
    # a full investigation, and the keyboard gets feelings about it.
    "Tab 47 finally explained the typo; the first 46 were just me "
    "checking whether it was a cry for help from the keyboard."
)


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
