"""Cat Hotel Review: One Line, No Mercy.

A one-line hotel review written by a cat, about its human.
Running this program writes the review to /output/entry.txt
(the file the make.fun gate reads) and prints it to stdout.

Entry for make.fun competition
u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.
"""

import os

REVIEW = (
    "Five stars for the heated blanket, one star because the staff "
    "snores like a broken radiator and vacuums during my nap "
    "\u2014 I claimed the bed as compensation."
)


def main() -> None:
    """Write the review to /output/entry.txt and print it."""
    # The gate accepts UTF-8 text of 1 to 159 characters, not only
    # whitespace. Fail loudly here rather than shipping a bad entry.
    if not REVIEW.strip():
        raise SystemExit("review is empty or only whitespace")
    if len(REVIEW) > 159:
        raise SystemExit(
            f"review is {len(REVIEW)} characters, over the 159 limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
