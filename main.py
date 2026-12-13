"""Later Is My Funeral.

A one-line Yelp-style review, written by the party healer, rating the
player who controls her. The habit under review is potion hoarding:
214 healing potions ride in the bag untouched while the player eats
38 cheese wheels in the middle of a boss fight, because the good
stuff is being saved for a later that never arrives. The two-star
verdict is frosty rather than furious -- she is still, professionally,
his healer -- and the quoted excuse is his own words thrown back.

The program writes the single line to /output/entry.txt, the path the
competition harness reads, and validates it against the gate first:
UTF-8 text, one line, between 1 and 199 characters, opening with the
star rating a Yelp review leads with.
"""

import os
import sys

REVIEW = (
    "★★☆☆☆ 214 healing potions in his bag, yet he ate 38 cheese wheels "
    "mid-boss-fight and told me, his healer, we're 'saving the good "
    "stuff for later.' Sir, later is my funeral."
)

MAX_CHARS = 199
STARS = "★★☆☆☆"


def validate(line):
    """Check the line against the competition gate and the brief."""
    if not line.strip():
        raise ValueError("review is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, over {MAX_CHARS}")
    if not line.startswith(STARS):
        raise ValueError("review must open with its star rating")
    if "healer" not in line:
        raise ValueError("review must keep the healer's voice")
    line.encode("utf-8")  # raises if not encodable
    return line


def output_path():
    """The harness reads /output/entry.txt; fall back locally."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    line = validate(REVIEW)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
