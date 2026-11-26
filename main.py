#!/usr/bin/env python3
"""Self-checkout entry: one funny line from a smug, petty machine.

Stdlib only. Writes the entry to /output/entry.txt.
"""

import os

ENTRY = "Beep \u2014 fourteen energy drinks, no food, and you're bagging them like stolen organs at 2:47 a.m. The bagging area has filed a complaint, sir, and the cashier is pretending not to know you."
assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
