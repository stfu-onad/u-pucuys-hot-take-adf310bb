"""Hot Take entry: writes the entry line to /output/entry.txt.

One controversial-but-true sentence about AI coding agents, 1-199 chars.
No network, no clock, no environment access; Python 3 stdlib only.
"""

import os

ENTRY = "AI coding agents don't write software \u2014 they generate homework that a senior engineer must grade, fix, and rewrite before it ships."


def main():
    # Bounty rule: entry must be 1-199 characters.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
