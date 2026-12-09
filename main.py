#!/usr/bin/env python3
"""Write the final Madam Moiselle DIY perfume recipe to /output/entry.txt.

Deterministic: the same fixed text on every run, no randomness, no network,
no dependencies. The entry is exactly 280 characters (the gate allows 1-280).
"""

import os

ENTRY = (
    "Madam Moiselle dupe:25ml perf alcohol;"
    "orange 6,mandarin 5,bergamot 4,orange blossom 3,"
    "Turkish rose 4,jasmine 3,ylang ylang 3,mimosa 2,"
    "patchouli 3,vetiver 2,tonka 2,vanilla 2,white musk 2,opoponax 1."
    "Age 4wk dark,shake wkly."
    "Patch-test 24h;bergamot phototoxic,no sun."
    "Citrus-rose-musk"
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-280 characters. Fail loudly rather
    # than silently writing an invalid entry.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
