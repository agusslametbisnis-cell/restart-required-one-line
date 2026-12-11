#!/usr/bin/env python3
"""Entry for make.fun bounty: Restart Required to Update — The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line (164 characters, one line of plain text) to /output/entry.txt.

The line: the updater waited until the worst possible moment — render at
97%, bug finally fixed, 40 tabs open, nothing saved — and then picked now.
"""

import os

ENTRY = (
    "Restart required to install updates. We waited until your render hit 97%, "
    "you fixed the bug, and opened 40 unsaved tabs \u2014 then picked now. "
    "Nothing unsaved survives."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Plain-text one-liner gate: single line, no links.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert "http" not in ENTRY.lower(), "no links allowed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
