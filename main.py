#!/usr/bin/env python3
"""Kitchen Candle challenger: a small first-timer test tin recipe card,
written to /output/entry.txt as UTF-8 within the 1000-character cap."""

import os
from pathlib import Path

RECIPE = """First-timer test tin — small original inspired-by Mahogany Teakwood from the public notes: rich mahogany, black teakwood, dark oak, frosted lavender.
You need: 120ml travel tin (60mm), one pre-tabbed ECO-6 wick (120mm, ~0.9g), 100g soy wax (Golden 464), 8g fragrance = 8% of the wax: 3g mahogany, 2.6g black teakwood, 1.6g dark oak, 0.8g frosted lavender. Total fill 108g.
1) Weigh everything on a kitchen scale; in a batch this small, guessing fragrance ruins balance.
2) Stick wick in centre, clip upright with a peg across the tin.
3) Melt the wax in a heatproof jug in simmering water to 80C (176F).
4) Cool to 65C (149F), add fragrance, stir 2 minutes, pour at 54C (129F) leaving 8mm headspace.
5) Leave overnight. Rough top? Smooth with 5 seconds of warm hairdryer air.
Cure 7 days, then test-burn: flame drowning means next tin needs one wick size up. Note the scent daily — small tins are for learning.
Safety: never move a lit candle, and keep it where children and pets cannot reach."""

LIMIT = 1000


def emit(folder):
    card = RECIPE.strip()
    if not 1 <= len(card) <= LIMIT:
        raise SystemExit(f"recipe card is {len(card)} chars; allowed 1-{LIMIT}")
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    # Encode explicitly so the file is UTF-8 with plain LF endings anywhere.
    (target / "entry.txt").write_bytes((card + "\n").encode("utf-8"))


def main():
    # ENTRY_OUT_DIR is only for my local check; grading uses /output.
    emit(os.environ.get("ENTRY_OUT_DIR", "/output"))


if __name__ == "__main__":
    main()
