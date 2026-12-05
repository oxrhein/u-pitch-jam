#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

The pitch is "Last Light Library", a game about the last librarian
in a library that rewrites itself every night. The hook makes the
threat personal — shelve the books before they shelve you — and the
first thirty seconds are a concrete little errand: grab a runaway
book, read its first line, carry it to the right wing before the
shelves shuffle. That loop is small enough for a tiny 2D game, and
it is easy to picture, so a reader can explain it to a friend.

Replayability is the pitch's whole point, and the last line names
three things that change every run: a new floor plan, new
book-beasts, and new shelf curses. No two shifts share the same
map, so a hundred plays sounds plausible rather than promised.

The program writes exactly that pitch — four lines, no trailing
newline — to entry.txt in the output folder and nothing else. The
gate wants UTF-8 text of 1 to 800 characters that is not only
whitespace, and the checks below enforce the pitch's own limits too:
exactly four lines and at most 120 words.
"""

import os
from pathlib import Path

# Last Light Library — the library rewrites itself every night, and
# the librarian is the last line of defence against its own shelves.
# Four lines, no trailing newline: Name, Hook, Core loop, Why replay.
ENTRY_TEXT = (
    "Last Light Library\n"
    "You are the last librarian in a library that rewrites itself every night — shelve the books before they shelve you.\n"
    "In the first 30 seconds you grab a runaway book, read its first line, and carry it to the right wing before the shelves shuffle.\n"
    "Every night deals a new floor plan, new book-beasts, and new shelf curses, so no two shifts ever share the same map."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_pitch(text: str) -> None:
    """Four lines, plain text, within the pitch limits."""
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 800, "entry must be 1-800 characters"
    assert text.count("\n") == 3, "entry must be exactly four lines"
    assert len(text.split()) <= 120, "entry must be at most 120 words"


def main() -> None:
    check_pitch(ENTRY_TEXT)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the pitch.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_TEXT
    assert 1 <= len(written) <= 800
    assert written.count("\n") == 3
    assert len(written.split()) <= 120
    # Byte-exact: the file must hold the pitch and nothing else — no
    # trailing newline, no BOM, no padding, so the gate sees exactly
    # four lines and the judge reads exactly that.
    assert target.read_bytes() == ENTRY_TEXT.encode("utf-8")
    assert target.stat().st_size == len(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
