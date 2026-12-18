#!/usr/bin/env python3
"""Lying on the Signature Line.

A pillow texts its owner at midnight. The message reads like a
delivery-confirmation form, then turns into a quiet accusation:
the signature line has been occupied for hours, and the receipt
cannot be confirmed until the sleeper finally gets up.
"""

import os

ENTRY_TEXT = (
    "Please sign form P-12 to confirm receipt of this pillow. "
    "You have been lying on the signature line for four hours."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, text=ENTRY_TEXT):
    """Write the final line to the output file, creating dirs as needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    # Midnight: the pillow files its paperwork.
    write_entry()


if __name__ == "__main__":
    main()
