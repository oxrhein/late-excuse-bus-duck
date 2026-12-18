"""One Line: The Funniest Excuse for Being Late to Work.

A make.fun micro entry. Running this program writes the excuse to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (or ``./output`` when the
variable is not set), exactly as the judge should read it.
"""

import os
from pathlib import Path

# The joke in one line: an everyday antagonist (the morning bus) gets
# hijacked by a duck, the fare escalates to bread, and the standoff
# collapses on the very final word — a receipt.
# Short premise title for the submission: "Duck Demanded Bread Fare".
EXCUSE = (
    "Sorry I'm late — a duck took the driver's seat on my bus and "
    "demanded the fare in bread, and negotiations collapsed when I "
    "offered a receipt."
)


def output_directory() -> Path:
    """Return the harness output directory, falling back to ./output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path.cwd() / "output"


def main() -> None:
    # The brief caps the excuse at 160 characters and the sealed gate
    # accepts 1-500 UTF-8 characters, so check the tighter bound first.
    assert 1 <= len(EXCUSE) <= 160, "excuse is outside the brief"
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    # No trailing newline: the gate counts characters, so the file holds
    # the line exactly as it should be judged and nothing else.
    entry_path.write_text(EXCUSE, encoding="utf-8")
    print(f"wrote {len(EXCUSE)} characters to {entry_path}")


if __name__ == "__main__":
    main()
