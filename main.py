import os

# Sharpened draft: concrete details added.
ENTRY = "10ml roller: 8ml perfumer's alcohol, 1ml jojoba. Base: patchouli, vetiver, vanilla, white musk. Heart: rose, jasmine, lychee. Top: bergamot, Sicilian orange. Rest 48 hours."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
