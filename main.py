#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Entry for the make.fun bounty of the same name. The program writes one
line, at most 199 characters, to /output/entry.txt: the brutally honest
version of the 'Restart Required to Install Updates' popup.

Five candidate lines were drafted and scored against the judge's
published criteria (wit, painful realism, worst-possible timing, and
vivid specificity) before this one was picked. It won because every
clause is a concrete sting: twelve bugs the user has never met, a
restart timed for the middle of a presentation, forty-seven unsaved
tabs, and the file everyone has named FINAL_v9_REAL. The punchline
lands on the filename, the most specific object in the line.

Run locally:

    python3 main.py

Writes the line to /output/entry.txt (or ./output/entry.txt when
/output is not writable), and prints its character count.
"""
import os
import sys

# The entry: one line, inside the 199-character gate, no blank line.
# 'Restart required to install updates' stays verbatim up front so the
# popup is unmistakable; the honesty is everything after the colon.
LINE = (
    "Restart required to install updates: this fixes 12 bugs you've "
    "never met, by restarting during your presentation and taking "
    "47 unsaved tabs and FINAL_v9_REAL with it."
)

MAX_CHARS = 199


def check_line(line: str) -> None:
    """Refuse anything the gate would refuse: empty, multiline, too long."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(out_dir: str, line: str) -> str:
    """Write the line to entry.txt under out_dir; return the full path."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads the output as another user: keep it world-readable.
    os.chmod(out_path, 0o644)
    return out_path


def main() -> int:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        out_path = write_entry(out_dir, LINE)
    except OSError:
        # Local fallback: /output is not writable outside the sandbox.
        local_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        out_path = write_entry(local_dir, LINE)
    print(f"Wrote {len(LINE)} of {MAX_CHARS} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
