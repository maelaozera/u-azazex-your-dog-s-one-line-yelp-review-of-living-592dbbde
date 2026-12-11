"""Entry for "Your Dog's One-Line Yelp Review of Living With You".

Writes a single-line, Yelp-style review of living with its owner,
from the dog's point of view, to /output/entry.txt.
"""

import os

REVIEW = (
    "★★★★☆ Ate her left slipper again — she blames the neighbour "
    "who never says hello. Still, her lap is warm and the sofa smells "
    "like her. Would nap here again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
