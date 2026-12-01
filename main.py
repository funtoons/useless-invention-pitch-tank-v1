"""The Useless Invention Pitch Tank — entry program.

Writes a single one-line pitch (<=200 chars) selling a completely useless
everyday invention to /output/entry.txt. Deterministic, offline, stdlib-only.
"""

import os

ENTRY = (
    "The Waterproof Towel repels 100% of water, including the water on you "
    "\u2014 the towel stays bone dry, and you stay wet."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the entry must be 1-200 characters of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
