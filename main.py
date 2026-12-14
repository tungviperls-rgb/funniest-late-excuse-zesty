#!/usr/bin/env python3
"""Write one single-sentence late excuse to /output/entry.txt.

The excuse is a single sentence with a specific time, a named
94-year-old neighbour, and a witness who has to vouch for the
speaker before security lets them leave the building.
"""

import os

ENTRY = (
    "Sorry, I left at 7:40, but the lobby face scanner kept "
    "calling me Mrs. Delgado, 94, and security let me out after "
    "the real Mrs. Delgado vouched for me."
)


def main() -> None:
    """Write the entry to the harness output path, with a local fallback."""
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
