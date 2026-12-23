"""The Rehydrated Onion Trick.

Entry: Soak 1 tsp dried diced onion in warm water; drain. Sear a thin 45g beef patty, salt, melt American cheese; soft steamed bun, 2 dill chips, ketchup, mustard.
"""

import os

ENTRY = "Soak 1 tsp dried diced onion in warm water; drain. Sear a thin 45g beef patty, salt, melt American cheese; soft steamed bun, 2 dill chips, ketchup, mustard."

assert "\n" not in ENTRY
assert len(ENTRY) <= 160


def main():
    print(ENTRY)
    print(len(ENTRY))
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        # Fallback: the entry and its character count are already printed above.
        pass


if __name__ == "__main__":
    main()
