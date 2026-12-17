#!/usr/bin/env python3
"""Write one short cold brew concentrate recipe to /output/entry.txt."""

import os

ENTRY = (
    "100g medium-roast coffee, coarse as breadcrumbs, +800g cold water "
    "(1:8) in a jar. Stir 30s, cover, steep 16h room temp. Filter; "
    "secret: never squeeze grounds. Dilute 1:1 over ice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
