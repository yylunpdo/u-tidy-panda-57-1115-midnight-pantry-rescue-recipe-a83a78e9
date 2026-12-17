#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards.

Pure-stdlib program: writes one midnight pantry rescue recipe card
(600-950 characters, hard cap 1000) to /output/entry.txt, or to a
path given as argv[1] for local tests.

The dish is a smoky chickpea-tomato skillet built only from tins,
spices, oil and bread a tired cook already has: exact ratios, a
timed step-by-step method, and one pro tip (the starchy chickpea
liquid makes the tomato sauce silky, like cream, for free).
"""
import os
import sys

CARD = """\
Midnight Smoky Chickpea-Tomato Skillet with Crispy Cumin Oil
(1 pan, 15 minutes, serves 1 hungry cook)
You need: 1 x 400g tin chickpeas, drained (save 60ml liquid);
200g tinned tomatoes; 2 tbsp olive oil; 1 tsp smoked paprika;
1/2 tsp each cumin, garlic powder, sugar; 1 tsp vinegar;
3/4 tsp fine salt; pinch of chilli flakes; 1 thick bread slice.
1. Heat 1 tbsp oil on medium-high. Fry chickpeas 4 minutes,
shaking twice, until golden spots appear.
2. Lower to medium. Add remaining oil and all spices; sizzle
20 seconds only.
3. Add tomatoes, salt, saved liquid. Simmer 6-7 minutes,
mashing a quarter of the chickpeas, until glossy, spoon-thick.
4. Toast bread in a dry pan, 1 minute a side; cut soldiers.
5. Off heat, stir in vinegar. Taste: smoky, tangy, a little
sweet. Eat from the pan, soldiers for scooping.
Pro tip: never tip all the chickpea liquid away - its starch
turns thin tomato juice silky like cream, no dairy needed.
"""


def main() -> int:
    text = CARD.rstrip("\n") + "\n"
    assert 600 <= len(text) <= 950, len(text)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
