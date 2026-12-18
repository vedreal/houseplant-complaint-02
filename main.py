#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to /output/entry.txt."""

import os

ENTRY = "It's been a week without water. The cactus offered me a sip of his. THE CACTUS."


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
