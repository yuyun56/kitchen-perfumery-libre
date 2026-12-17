#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes one short, simple DIY perfume recipe to /output/entry.txt.
An original inspired-by interpretation of Libre's public notes,
not the proprietary formula. Every ingredient is listed in grams
for a single small 30 g bottle.
"""
import os

ENTRY = """Lavender After Dark — a Libre-inspired kitchen perfume (one 30 g bottle)

An original inspired-by blend built on Libre's public notes, not the
proprietary formula. You need a 0.01 g kitchen scale, a small glass
beaker, a pipette, and a clean 30 ml spray bottle.

Ingredients (grams)
Top:    lavender essential oil 0.90 g, mandarin essential oil 0.60 g,
        blackcurrant (cassis) accord 0.30 g, petitgrain essential oil 0.30 g
Heart:  lavender absolute 0.60 g, orange blossom absolute 0.90 g,
        jasmine absolute 0.60 g
Base:   musk accord 0.90 g, vanilla absolute 0.60 g,
        cedarwood essential oil 0.45 g, ambergris accord (synthetic) 0.15 g
Carrier: perfumer's alcohol 23.10 g, distilled water 0.60 g
Total: 30.00 g (fragrance 6.30 g, about 21% — a strong eau de parfum).

Method
1. Weigh the base notes into the beaker, then the heart, then the top.
   Swirl gently for a minute; the blend should look clear and golden.
2. Add the perfumer's alcohol slowly while swirling. Rest 48 hours,
   covered, away from light, then stir in the distilled water.
3. Macerate 2-3 weeks in a dark cupboard, shaking gently once a day
   for the first week. The sharp alcohol edge softens as it rests;
   if the lavender shouts over the orange blossom after week two,
   add 0.30 g more perfumer's alcohol and rest it three more days.
4. Chill in the fridge overnight, pour through a coffee filter into
   the spray bottle, and label it with the date. Use within 12 months.

Safety: patch-test first — one spray on the inner elbow, wait 24 hours,
and stop using it if redness or itching appears. Check each supplier's
IFRA limits for your oils, keep away from eyes and broken skin, and
remember the finished perfume is flammable until it dries."""

REQUIRED_NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris", "patch-test",
)


def validate(text):
    low = text.lower()
    for note in REQUIRED_NOTES:
        if note not in low:
            raise ValueError(f"recipe is missing {note!r}")
    if " g" not in text:
        raise ValueError("ingredients must be listed in grams")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
