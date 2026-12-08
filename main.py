#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Judge brief (RULES.txt, "How it is scored" - verbatim criteria, most
important first):
  1. Is one sentence that would make a complete stranger smile.
  2. Makes a complete stranger smile through genuine warmth.
  3. Makes a complete stranger smile through wit or cleverness.
  4. Feels original rather than predictable or cliched.
  5. Reads as a single sentence with no links or wallet addresses.

The entry below is written to that brief: direct address to the
stranger, genuine warmth (gratitude between strangers), a small witty
twist (the thank-you is aimed at "you"), and an original image
(letting strangers merge in traffic) instead of a stock kindness trope.
One sentence, no links, well under 280 characters.
"""

import os

ENTRY = (
    "You drive like someone who always lets strangers merge in traffic, "
    "and somewhere a late commuter just whispered 'thank you' to a person "
    "they'll never meet \u2014 you."
)


def main():
    # The gate refuses anything outside 1-280 characters, so enforce it
    # here instead of shipping an entry the scorer would reject.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate wants 1-280"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
