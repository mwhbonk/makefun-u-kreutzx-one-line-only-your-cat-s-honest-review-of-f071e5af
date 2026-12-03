"""One Line Only: Your Cat's Honest Review of You.

The entry is a single line written to /output/entry.txt: a star-rated
review in which the cat judges its human. The design, against the
judge's brief, in order:

1. Cat's voice first: it opens like a review ("Two stars:") and the
   verdict is the cat's, not the human's.
2. Twist: the review is really an employment decision — the human is
   kept, not praised, and only because of the 3am zoomies.
3. One concrete detail does the work: the laptop is the cat's warm
   bed, and it types under the cat.
4. Tight: food, doors, laptop and zoomies in one sentence, nothing
   wasted. No can-opener or empty-bowl material anywhere.

Deterministic: the same bytes on every run, no input, no network,
no randomness.
"""

import os

LINE = "Two stars: food late, doors locked, my warm bed types under me \u2014 the 3am zoomies are the only reason I keep him."


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry must be 1 to 120 characters, got %d" % len(LINE))
    if LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
