"""Entry for "Your Dog's One-Line Yelp Review of Living With You".

Writes one Yelp-style review, from the dog's point of view, to
/output/entry.txt. The review carries a star rating, one specific
household complaint, and the reason the dog keeps coming back.
"""

import os

_PARTS = [
    "★★★★☆ — Verified napper: the human hides his half-eaten ",
    "slipper under the bed and calls it 'off-limits.' Rude. ",
    "But the sofa smells like him, so I stay. ",
    "Would drool here again.",
]

REVIEW = "".join(_PARTS)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
