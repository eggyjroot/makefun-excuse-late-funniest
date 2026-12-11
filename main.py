#!/usr/bin/env python3
"""Entry program for the late-excuse one-liner bounty.

The judged text lives in entry.txt next to this file: a hand
glued to a mug at 7:57 turns every wave into a toast, and the
speaker arrives late still toasting, newly elected toastmaster.
The program reads that file, proves the text fits the bounty
gate (a single printable line of 1 to 200 characters), and
writes it to /output/entry.txt. Nothing here touches the
network and the output is the same on every run.
"""

import re
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 200
PRINTABLE = re.compile(r"^[\x20-\x7e\u00a0-\uffff]+$")


def load_excuse() -> str:
    """Return the one excuse line stored beside this program."""
    source = Path(__file__).resolve().parent / "entry.txt"
    raw = source.read_text(encoding="utf-8")
    rows = [row.strip() for row in raw.splitlines() if row.strip()]
    if len(rows) != 1:
        sys.exit(f"entry.txt must hold exactly one line, found {len(rows)}")
    return rows[0]


def check_gate(excuse: str) -> None:
    """Fail loudly when the excuse breaks the bounty gate."""
    if not MIN_CHARS <= len(excuse) <= MAX_CHARS:
        sys.exit(
            f"excuse is {len(excuse)} characters; "
            f"the gate allows {MIN_CHARS} to {MAX_CHARS}"
        )
    if not PRINTABLE.match(excuse):
        sys.exit("excuse must be printable text on a single line")


def write_entry(excuse: str) -> Path:
    """Write the excuse where the scorer reads it.

    The scorer reads /output/entry.txt as UTF-8 text; the
    trailing newline keeps the file a well-formed text line
    without adding a second line of content.
    """
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse + "\n", encoding="utf-8")
    return target


def main() -> None:
    excuse = load_excuse()
    check_gate(excuse)
    target = write_entry(excuse)
    print(f"{target} written: {len(excuse)} characters, {len(excuse.encode())} bytes")


if __name__ == "__main__":
    main()
