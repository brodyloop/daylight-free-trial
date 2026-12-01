#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth entry: writes the one-star review of
the planet's daylight free trial to /output/entry.txt."""

import os

LINE = "★☆☆☆☆ One star. The free trial of daylight ends at 5 p.m. in winter and nobody in support will explain why."
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def write_entry() -> None:
    # Create the output directory if missing; never delete /output or its contents.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


def main() -> None:
    # The bounty caps a review at under 160 characters; refuse to write
    # anything longer rather than silently submitting an over-long line.
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"review is {len(LINE)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in LINE:
        raise ValueError("review must be a single line")
    write_entry()


if __name__ == "__main__":
    main()
