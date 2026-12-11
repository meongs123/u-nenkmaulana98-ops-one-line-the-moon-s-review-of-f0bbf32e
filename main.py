#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

A single sentence, spoken by the Moon, is the whole entry. This program
exists only to place that sentence at /output/entry.txt exactly as
written below: 117 bytes of UTF-8, one line, no trailing newline.
Nothing here reads the clock, the network, the environment, or any
file, so two runs always leave byte-identical output behind.
"""

import os

REVIEW = (
    "Your day was six hours when I was young; you stretched it to "
    "twenty-four and still insist there is never enough time."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def _entry_bytes():
    """Encode the review once and sanity-check the gate limits.

    The bounty accepts 1-140 UTF-8 characters on a single line, so a
    literal that ever drifted past those bounds should fail here,
    loudly, instead of producing an entry the gate would reject.
    """
    assert 1 <= len(REVIEW) <= 140, "entry must be 1-140 characters"
    assert "\n" not in REVIEW and "\r" not in REVIEW, "one line only"
    data = REVIEW.encode("utf-8")
    assert data.decode("utf-8") == REVIEW, "entry must round-trip as UTF-8"
    return data


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(target, "wb") as handle:
        handle.write(_entry_bytes())


if __name__ == "__main__":
    main()
