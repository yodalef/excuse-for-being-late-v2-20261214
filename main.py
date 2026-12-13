"""Emit the single excuse prepared for this entry."""

import os
from pathlib import Path


MAXIMUM_CHARACTERS = 200
# Domestic hardware, suddenly fluent in office procedure.
EXCUSE = (
    "Sorry I'm late. My front door demanded a performance review before "
    "opening; apparently I've been turning the knob without feedback."
)


def deliver_line() -> None:
    if not 1 <= len(EXCUSE) <= MAXIMUM_CHARACTERS:
        raise ValueError("The excuse falls outside the permitted length.")

    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver_line()
