# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/tranquilnaturevista-code/kitchen-perfumery-la-vie/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/tranquilnaturevista-code/kitchen-perfumery-la-vie/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Entry for the make.fun bounty [Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b) ($2 pool, free to enter).

## What it does

`main.py` deterministically writes one short, original DIY perfume
recipe (inside the 1-800 character UTF-8 gate, no trailing newline)
to `/output/entry.txt`. The recipe is an inspired-by blend built
only from the public notes -- blackcurrant and pear on top; iris,
jasmine and orange blossom in the heart; praline, vanilla,
patchouli and tonka bean in the base -- not the proprietary
formula. Every ingredient is weighed in grams on a 0.1 g kitchen
scale: the nine note oils sum to 6.0 g plus 24.0 g of perfumer's
ethanol, a 30.0 g batch at 20% oils. Numbered steps cover mixing
order (base, heart, then top), capping and rolling, and a 14-day
maceration with paper tests on days 7 and 14. The text closes with
one patch-test note. The program validates the text against the
gate before writing it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

For a local test without touching `/output`, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/kitchen-perfumery-out python3 main.py
```

## License

MIT - see [LICENSE](LICENSE).
