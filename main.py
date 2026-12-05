"""What Your Rice Cooker Has Been Waiting to Say.

Writes the entry to /output/entry.txt (UTF-8, exactly one line, 1-140 chars).

The line is built in two parts: the grievance (seven years of blame held in)
and the punchline, saved for the last few words.
"""

import os

SETUP = (
    "You scraped my burnt bottom in 2019, blamed the steam, never said sorry"
)
PUNCHLINE = (
    "I've kept every dinner warm since, including the ones you forgot."
)

ENTRY = SETUP + " \u2014 " + PUNCHLINE


def main():
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
