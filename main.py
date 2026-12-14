import os

# First draft of the entry.
ENTRY = "Mix bergamot and orange over rose, jasmine and lychee, on patchouli, vetiver, vanilla and white musk, in alcohol and jojoba."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
