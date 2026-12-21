#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe — make.fun bounty entry."""
import os
from pathlib import Path
RECIPE = "Good Girl-inspired (not affiliated), 20g batch: almond oil 0.4g, coffee absolute 0.3g, tuberose absolute 0.5g, jasmine sambac absolute 0.6g, tonka bean absolute 0.4g, cacao absolute 0.3g, vanilla absolute 0.5g, perfumer's alcohol 17g. 1) Weigh absolutes into amber glass; add alcohol in 3 parts, swirling 60 seconds each. 2) Cap, shake 30 seconds, rest 24h; if cloudy, chill 12h and paper-filter. 3) Macerate dark and cool 21 days, shaking daily in week 1, then weekly; rest 48h before bottling. 4) Patch test 1 drop on inner elbow, wait 24h; stop if redness or itching. Use cosmetic-grade materials; never ingest; keep from eyes, flame and children; label with the date. Coffee-almond opens, white florals bloom, tonka-cacao-vanilla dries warm."
def publish() -> Path:
    assert len(RECIPE) <= 1000
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(RECIPE + "\n", encoding="utf-8")
    return saved
if __name__ == "__main__":
    publish()
    print(RECIPE)
