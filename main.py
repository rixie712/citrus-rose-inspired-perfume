import os

# Citrus over rose-jasmine over musky vanilla, from the public note pyramid.
LINES = [
    "Citrus Rose, an original inspired-by blend (not the commercial "
    "formula) - 10ml roller:",
    "You need: 8ml perfumer's alcohol (or high-proof vodka), 1ml jojoba "
    "oil, essential/fragrance oils, small glass bottle.",
    "Base first: 3 drops patchouli, 1 vetiver, 2 vanilla, 2 white musk. "
    "Heart: 4 rose, 3 jasmine, 1 lychee. Top: 4 bergamot (FCF), "
    "4 Sicilian orange.",
    "Roll gently 30 seconds; rest 48 hours in a dark cupboard, shaking "
    "once daily.",
    "Wear: one roll on each wrist, do not rub. Patch-test first; keep off "
    "broken skin and away from flame. Bright citrus opens, rose-jasmine "
    "blooms, warm musky vanilla stays.",
]
ENTRY = "\n".join(LINES)


def entry_text():
    """Return the ordered recipe a beginner can mix this afternoon."""
    return ENTRY


def main():
    """Write the recipe to /output/entry.txt for the judge."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
