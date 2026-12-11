#!/usr/bin/env python3
"""Entry u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670 — Baccarat Rouge 540: Write the Home Recipe.
Writes the entry text to /output/entry.txt using only the standard library; output is deterministic.
"""
import os

TEXT = "Baccarat Rouge 540, at home — inspired-by, not a copy.\n\nMakes 10 ml at 20% parfum strength. You need: perfumer's alcohol 8 ml; saffron infusion 6 drops; jasmine absolute 4 drops; amberwood 9 drops; ambergris tincture 3 drops; fir balsam 5 drops; cedarwood 5 drops; ambroxan 3 drops; oakmoss absolute 2 drops; sugar-cane absolute 3 drops. (Buy: aromachemical suppliers online, or a local soap-making shop.)\n\n1. Base first: amberwood, ambergris, fir balsam, cedar, oakmoss, ambroxan, sugar cane. Swirl 30 seconds.\n2. Heart and top: jasmine, then saffron last. Swirl again.\n3. Top up with the alcohol, cap, shake 20 seconds.\n4. Macerate 21 days in a dark cupboard; shake the bottle weekly.\n5. Wear: one spray per wrist, never more than two. Test on paper first; if saffron shouts over the amber after 21 days, rest it 7 more.\nStore upright, away from light and heat; keeps 12 months. It has settled when the first minute smells of saffron and the dry-down stays warm amber for 6+ hours."
MAX_CHARS = 1000
ONE_LINE = False

def validate(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if ONE_LINE and ("\n" in text or "\r" in text):
        raise SystemExit("entry must be exactly one line")

def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
