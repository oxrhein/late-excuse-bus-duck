"""One Line: The Funniest Excuse for Being Late to Work.

Writes the excuse to entry.txt in $MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

# One concrete absurd scene: a duck commandeers the morning bus,
# escalates the fare to bread, and the standoff dies on the very last
# word — a receipt. Short premise title: "Duck Demanded Bread Fare".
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
    # The brief caps the excuse at 160 characters; the gate allows 1-500.
    assert 1 <= len(EXCUSE) <= 160, "excuse is outside the brief"
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    # No trailing newline: write the line exactly as it should be judged.
    entry_path.write_text(EXCUSE, encoding="utf-8")
    print(f"wrote {len(EXCUSE)} characters to {entry_path}")


if __name__ == "__main__":
    main()
