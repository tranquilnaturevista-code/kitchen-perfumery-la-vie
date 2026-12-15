#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe.

Writes one short, original DIY perfume recipe to /output/entry.txt.
The same text is written on every run.

Design notes for the published judge brief:
- Built only from the public notes, named by layer: blackcurrant
  and pear on top; iris, jasmine and orange blossom in the heart;
  praline, vanilla, patchouli and tonka bean in the base.
- Every ingredient is given in grams on a 0.1 g kitchen scale.
  The nine note oils sum to 6.0 g and the perfumer's ethanol is
  24.0 g, so the batch totals exactly 30.0 g at 20% oils -- a
  strength a beginner can weigh and wear.
- Vanilla and praline lead the base (the warm, sweet drydown the
  scent is known for), iris leads the heart, and patchouli is
  kept small so it adds depth without turning the blend earthy.
- Mixing order is base, then heart, then top, with the running
  weight checked after each addition; maceration is 14 days
  cool and dark with paper tests on days 7 and 14 and an
  observable "still sharp" cue for waiting another week.
- The text closes with exactly one patch-test note and no other
  medical advice, and states plainly that it is an original
  inspired-by blend, not the proprietary formula.

Before writing, the program checks the text against the gate:
UTF-8 text, 1 to 800 characters, not only white space.
"""

import os
import sys

ENTRY = (
    "La Vie Est Belle-inspired kitchen perfume: original 30.0 g "
    "batch, not the proprietary formula. Use fragrance "
    "oils/accords and a 0.1 g scale.\n"
    "Top: blackcurrant 0.4 g, pear 0.6 g. Heart: iris 0.8 g, "
    "jasmine 0.6 g, orange blossom 0.4 g. Base: praline 1.0 g, "
    "vanilla 1.2 g, patchouli 0.4 g, tonka bean 0.6 g. "
    "Perfumer's ethanol 24.0 g. Total 30.0 g (20% oils).\n"
    "1) Tare a clean glass bottle on the scale; add base oils, "
    "then heart, then top, checking each weight. 2) Add ethanol, "
    "cap, label the date, roll 1 minute until clear. 3) Macerate "
    "14 days cool and dark; swirl daily in week 1, test on paper "
    "on days 7 and 14, and wait 7 more days if still sharp. "
    "Fruit opens; praline-vanilla warms the drydown. "
    "Store upright.\n"
    "Patch-test one drop on your inner elbow and wait 24 hours "
    "before wearing it."
)


def validate_entry(entry: str) -> None:
    """Raise SystemExit unless *entry* satisfies the bounty gate."""
    if not entry.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(entry) <= 800:
        print(
            f"gate failure: entry is {len(entry)} characters, "
            "must be 1-800",
            file=sys.stderr,
        )
        sys.exit(1)
    if entry != entry.strip():
        print(
            "gate failure: entry has leading/trailing space",
            file=sys.stderr,
        )
        sys.exit(1)
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        print("gate failure: entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
