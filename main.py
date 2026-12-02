#!/usr/bin/env python3
"""Entry program: The Midnight Toast Recipe Contest.

A single-slice toast recipe built from four ordinary pantry staples.
The program assembles the recipe text and writes it to /output/entry.txt.
Pure standard library, deterministic, no network access, no arguments.
"""

from pathlib import Path

# One sentence per step, joined with a single space — the recipe reads as
# one flowing paragraph, exactly as the contest entry should appear.
SENTENCES = [
    "Midnight Cheese-Skirt Toast.",
    "One thick slice of white bread.",
    "Mash 1 tbsp soft butter with 1 small grated garlic clove; spread over one side.",
    "Scatter 1/3 cup finely grated cheddar in a cold nonstick pan and press the buttered side down onto it, cheese spilling past the edges.",
    "Cook on medium 3-4 minutes, untouched, until the cheese fries into a lacy amber skirt and the middle turns to lava.",
    "Slide out whole, rest 30 seconds, drizzle 1 tsp honey in a zigzag.",
    "Salty crunch, garlicky butter, molten center, sweet shine.",
]

ENTRY_TEXT = " ".join(SENTENCES)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
