#!/usr/bin/env python3
"""A kitchen perfumery recipe in grams, printed and saved as entry.txt.

The recipe: a 20g Good Girl-inspired batch with every public note weighed
in grams, numbered mixing steps, 21 days of maceration, and a patch test.
"""

import os
from pathlib import Path

RECIPE = (
    "Good Girl-inspired (not affiliated), 20g batch: almond oil 0.4g, coffee absolute 0.3g, "
    "tuberose absolute 0.5g, jasmine sambac absolute 0.6g, tonka bean absolute 0.4g, "
    "cacao absolute 0.3g, vanilla absolute 0.5g, perfumer's alcohol 17g. "
    "1) Weigh absolutes into amber glass; add alcohol in 3 parts, swirling 60 seconds each. "
    "2) Cap, shake 30 seconds, rest 24h; if cloudy, chill 12h and paper-filter. "
    "3) Macerate dark and cool 21 days, shaking daily in week 1, then weekly; rest 48h before bottling. "
    "4) Patch test 1 drop on inner elbow, wait 24h; stop if redness or itching. "
    "Use cosmetic-grade materials; never ingest; keep from eyes, flame and children; label with the date. "
    "Coffee-almond opens, white florals bloom, tonka-cacao-vanilla dries warm."
)
CAP = 1000


def entry_text() -> str:
    """Return the recipe, checked against the bounty cap."""
    assert len(RECIPE) <= CAP, "one short recipe, no more"
    assert "\n" not in RECIPE, "exactly one line"
    return RECIPE


def publish() -> Path:
    """Write the recipe to entry.txt in the output directory."""
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(entry_text() + "\n", encoding="utf-8")
    return saved


if __name__ == "__main__":
    publish()
    print(entry_text())
