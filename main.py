#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one line to /output/entry.txt: the brutally honest version
of the "Restart Required to Install Updates" popup that appears
mid-work. The sealed scorer takes a single line of 1-199 UTF-8
characters.

The popup confesses what the real one never does: nothing the user
asked for was fixed, the settings moved again, and the unsaved doc
plus 40 open tabs are hostages. The closing threat -- we restart in
10 minutes anyway -- is the painful realism everyone recognises.
"""

import os

LINE = (
    "Restart required: we fixed nothing you asked for, moved your "
    "settings again, and your unsaved doc plus 40 tabs are "
    "hostages. Save now -- restarting in 10 minutes regardless."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 199:
        raise ValueError("entry line must be 1-199 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    # Honest popup rules: confess the useless fix, name the
    # hostages, and keep the countdown nobody can snooze forever.

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
