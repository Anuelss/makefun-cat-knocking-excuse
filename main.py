"""Write one funny line: the excuse a cat gave for knocking it over."""

import os

LINE = (
    "I didn't knock your mug over, I evicted it: it was squatting in my "
    "sunbeam, and unlike you, I enforce my property rights immediately "
    "\u2014 preferably onto the rug."
)


def main() -> None:
    """Write the single excuse line to /output/entry.txt and verify it."""
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise ValueError("The excuse must be one line of at most 280 characters.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read().strip()
    if written != LINE:
        raise RuntimeError("The written entry does not match the excuse line.")


if __name__ == "__main__":
    main()
