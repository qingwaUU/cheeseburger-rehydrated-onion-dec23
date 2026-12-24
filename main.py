"""Steam-Soft, Paper-Wrapped Classic.

The complete classic build in assembly order: a steam-softened bun with
toasted cut sides, a thin seared salted beef patty, gooey melted American
cheese, tart pickles, diced onion, ketchup and mustard — then the
signature fast-food finish: paper-wrap it for a minute so the steam fuses
cheese, bun and patty into one classic bite.
"""

import os

ENTRY = (
    "Steam-soft bun, toasted cut sides; sear thin salted beef, melt gooey "
    "American, add tart pickles, diced onion, ketchup and mustard; "
    "paper-wrap a minute to fuse."
)

# One line only, 159 characters: inside the 1-160 character cap.
assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 160


def main():
    print(ENTRY)
    print(len(ENTRY))
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        # Fallback: the entry and its character count are already printed.
        pass


if __name__ == "__main__":
    main()
