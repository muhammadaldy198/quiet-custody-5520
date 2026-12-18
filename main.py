"""Pillow text rebuild, custody mechanism.

Counting entry rents the dent; round one landed
4444 of 6405, paid three, far from the boundary.
This one escalates the relationship: flipped to
the cold side once too often, the pillow files
for custody of the good side. Legal threat wins.
"""

import os

TEXT = (
    "12:04 a.m. You flipped me to the cold side again. "
    "I have filed for custody of the good side."
)


def main() -> None:
    """Emit the gated midnight text."""
    assert 1 <= len(TEXT) <= 140 and TEXT.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
