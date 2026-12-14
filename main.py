import os

# An original inspired-by DIY citrus-rose perfume recipe built from public notes, not the commercial formula.
ENTRY = "Citrus Rose, an original inspired-by blend (not the commercial formula) - 10ml roller:\nYou need: 8ml perfumer's alcohol (or high-proof vodka), 1ml jojoba oil, essential/fragrance oils, small glass bottle.\nBase first: 3 drops patchouli, 1 vetiver, 2 vanilla, 2 white musk. Heart: 4 rose, 3 jasmine, 1 lychee. Top: 4 bergamot (FCF), 4 Sicilian orange.\nRoll gently 30 seconds; rest 48 hours in a dark cupboard, shaking once daily.\nWear: one roll on each wrist, do not rub. Patch-test first; keep off broken skin and away from flame. Bright citrus opens, rose-jasmine blooms, warm musky vanilla stays."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
