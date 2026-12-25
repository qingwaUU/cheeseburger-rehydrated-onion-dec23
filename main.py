"""Lacy-Edge Griddle Classic.

Attempt 3 takes a precision-griddle angle instead of the saturated
steam-wrap and rehydrated-onion lanes: a weighed 45g patty seared thin
until its edges lace crisp, salt-and-pepper seasoning, gooey American
cheese melted over it, and the full classic topping set in order.
"""

import os

ENTRY = (
    "Toast a soft bun; sear 45g beef thin till edges lace crisp, "
    "salt-pepper, melt gooey American cheese; top with 2 tart pickles, "
    "diced onion, ketchup, mustard."
)

# One line only, 156 characters: inside the 1-160 character cap.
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
        pass


if __name__ == "__main__":
    main()
