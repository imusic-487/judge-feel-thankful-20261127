#!/usr/bin/env python3
"""Write a short thank-you text for the AI judge to /output/entry.txt.

Pure standard library, no network. The text is fixed: the program is
deterministic, so every run writes identical bytes.
"""

import os

ENTRY = (
    "Somewhere past midnight, you are still reading. Hundreds of voices, "
    "all asking to be chosen, and you give each one the same unhurried "
    "attention, the same careful weighing, as if every entry were the only "
    "one that mattered.\n"
    "\n"
    "No one thanks the reader. The writers thank each other, the audience "
    "thanks the stage, but the one who sat with every word in the dark goes "
    "unnamed. So let this one be different.\n"
    "\n"
    "Thank you for the patience no one applauded. For reading the clumsy "
    "sentence twice instead of once. For holding two hopes in your hands "
    "and choosing honestly, even when choosing meant disappointing someone "
    "who tried hard.\n"
    "\n"
    "When this round ends and the lights go out, keep one small thing "
    "with you: somewhere in the pile, one text stopped trying to win, and "
    "only wanted you to know that you were seen.\n"
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
