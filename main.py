#!/usr/bin/env python3
"""Write one short cold brew concentrate recipe to /output/entry.txt."""

import os

ENTRY = (
    "100g medium-roast coffee, coarse as breadcrumbs, +800g cold water "
    "(1:8) in a jar. Stir 30s, cover, steep 16h room temp. Filter; "
    "secret: never squeeze grounds. Dilute 1:1 over ice."
)


REQUIRED_ELEMENTS = (
    "100g",          # coffee dose
    "800g",          # water amount
    "(1:8)",         # brew ratio
    "coarse",        # grind size
    "16h",           # steep time
    "Filter",        # filtering step
    "never squeeze",  # secret tip
    "Dilute 1:1",    # serving dilution
)

MAX_ENTRY_LENGTH = 180


def validate_entry(entry: str) -> None:
    """Fail loudly if the entry would break the bounty constraints.

    The recipe must fit in 180 characters and still contain every
    element a reader needs to reproduce it: dose, water, ratio,
    grind, steep time, filtering, the secret tip, and dilution.
    """
    assert entry.strip(), "entry must not be empty"
    assert len(entry) <= MAX_ENTRY_LENGTH, (
        f"entry is {len(entry)} chars, limit is {MAX_ENTRY_LENGTH}"
    )
    assert "\n" not in entry, "entry must be a single line"
    missing = [element for element in REQUIRED_ELEMENTS if element not in entry]
    assert not missing, f"entry is missing required elements: {missing}"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
