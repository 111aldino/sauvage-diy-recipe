#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes one short, original inspired-by Dior Sauvage recipe (from its public
notes) to /output/entry.txt. Deterministic: same bytes on every run.
"""

import os

ENTRY = """SAUVAGE-STYLE RECIPE \u2014 BY WEIGHT (10% EDT)
Weigh into amber glass: ambroxan 0.50 g, vanilla absolute 0.60 g (base); lavender oil 1.20 g, Sichuan pepper oil 0.40 g, star anise oil 0.30 g (heart); Calabrian bergamot oil 2.00 g (top). Add in base-heart-top order, then 5.6 g perfumer's alcohol; stir with a glass rod. Macerate 4 weeks, cool and dark, shaking twice weekly. Dilute with 34.4 g alcohol to 10% EDT (50 g total), rest 48 h. SAFETY: patch test inner arm, wait 24 h; alcohol is flammable \u2014 no flames, ventilate the room; store upright in a cool dark place, away from children."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    # Gate: entry must be 1-1000 UTF-8 characters, non-whitespace only.
    n_chars = len(ENTRY)
    assert 1 <= n_chars <= 1000, f"entry length {n_chars} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open(path, "wb") as f:
        f.write(data)
    # Round-trip check: read back and require byte-identical content.
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "round-trip mismatch: entry.txt differs from ENTRY"


if __name__ == "__main__":
    main()
