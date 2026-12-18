"""One-line excuse entry: a duck hijacks the morning bus over bread fare.

Writes the excuse, with no trailing newline, to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (falling back to ./output).
"""

import os
from pathlib import Path

# The whole entry: one absurd scene, an everyday antagonist (the duck
# driver), a specific escalation (fare demanded in bread), and the twist
# landing on the final word.
EXCUSE = (
    "Sorry I'm late \u2014 a duck took the driver's seat on my bus and "
    "demanded the fare in bread, and negotiations collapsed when I "
    "offered a receipt."
)


def output_directory():
    """Return where entry.txt belongs, creating it if needed."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    target = Path(configured) if configured else Path("output")
    target.mkdir(parents=True, exist_ok=True)
    return target


def main():
    # Brief caps the excuse at 160 characters; fail loudly rather than
    # shipping an over-length entry if the line is ever edited.
    if not 1 <= len(EXCUSE) <= 160:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, brief allows 160")
    destination = output_directory() / "entry.txt"
    # write_bytes keeps the file exactly the excuse text: UTF-8, and no
    # trailing newline sneaking in from a text-mode write.
    destination.write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
