#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You -- entry program.

Writes a single one-line dog-voiced Yelp review of its owner to
/output/entry.txt: the rating, the complaint, and the thing this dog
keeps coming back for. No extra output, no trailing newline.
"""
import os

ENTRY = (
    "\u2605\u2605\u2605\u2605\u2606 Came home smelling of three strange "
    "dogs, swore it was 'the vet.' Then ate his whole dinner on the "
    "floor beside my bowl until I forgave him. It worked. It always works."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
