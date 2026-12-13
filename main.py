"""Bitcoin Next Friday: one number, one reason.

Writes the entry line to /output/entry.txt when that directory exists,
otherwise prints it. Pure standard library.
"""

import os

ENTRY = (
    "BTC $91,480 next Friday: the Dec 18 quarterly options expiry pins "
    "price toward the $90k max-pain strike as dealers hedge into settlement."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
