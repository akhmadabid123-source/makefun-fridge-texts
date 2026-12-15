"""One-line entry: a fridge texts its owner at 3am.

It counted the fork tracks in the birthday cake and is keeping the
secret -- for now.
"""

import os

ENTRY = (
    "u up? I counted three fork tracks in the birthday cake at 2:47. "
    "I'll keep your secret, but stop telling people you're not a "
    "dessert person."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
