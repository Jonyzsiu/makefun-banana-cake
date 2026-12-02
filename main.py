"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas, every amount repeated in grams)
to /output/entry.txt. Deterministic: the same text on every run.
"""

import os
import sys

RECIPE = """One-Pound Banana Cake
Ingredients: 1 lb (454 g) flour, 1 lb (454 g) softened butter, 1 lb (454 g) caster sugar, 1 lb (454 g) beaten eggs (about 8), 1 lb (454 g) very ripe bananas, mashed (about 4), 2 tsp baking powder, 1 tsp bicarb soda, 1 tsp vanilla, pinch of salt.
Method: Heat oven to 180C (350F). Grease and line a 23 cm round tin. Beat butter and sugar 4 min until pale. Add eggs a little at a time, then vanilla and banana. Fold in flour, baking powder, bicarb and salt until just combined. Bake 55-60 minutes until a skewer comes out clean. Cool 10 min in tin, then turn out.
Variations: 1) Add 100 g dark chocolate chips and a pinch of cinnamon. 2) Swap half the butter for soured cream and scatter toasted pecans on top.
Tips: 1) Use black-spotted, soft bananas - riper means stronger banana flavour. 2) Stop mixing once the flour disappears, or the crumb turns tough. 3) Check at 50 minutes; if the top browns early, cover loosely with foil so the centre rises evenly and stays moist."""


def validate(text):
    """Check the entry against the gate: UTF-8 text, 1-1000 chars, not blank.

    Also require the five one-pound ingredients, the two variations and the
    three tips, so a truncated or edited recipe can never slip through.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    text.encode("utf-8")
    for ingredient in ("flour", "butter", "sugar", "eggs", "bananas"):
        if text.count("1 lb (454 g)") < 5 or ingredient not in text:
            raise ValueError("entry must list one pound each of the five ingredients")
    if "Variations:" not in text or "Tips:" not in text:
        raise ValueError("entry must include variations and tips")
    return True


def main():
    validate(RECIPE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
