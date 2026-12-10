#!/usr/bin/env python3
"""Donut Duel entry: Brown-Butter Glazed Ring Donuts.

Writes one donut recipe to /output/entry.txt. The recipe is a complete,
beginner-proof yeasted ring donut with exact amounts, timed steps with
temperatures, and a brown-butter glaze. Pure standard library, no I/O
besides the single output file.
"""

import os

RECIPE = """Brown-Butter Glazed Ring Donuts - makes 12

Dough: 500 g bread flour, 7 g instant yeast, 60 g sugar, 8 g salt, 2 large eggs (100 g), 200 ml milk at 35°C, 60 g soft butter.
Glaze: 60 g unsalted butter, 150 g icing sugar, 45 ml milk, 1 tsp vanilla, pinch of salt.

1. Mix flour, yeast, sugar, salt. Add eggs and milk; knead 8 minutes until smooth.
2. Knead in butter bit by bit, 5 minutes more, until glossy and springy.
3. Cover; prove 60-90 minutes at 21-24°C until doubled.
4. Roll 1 cm thick; cut 12 rings (8 cm cutter, 3 cm hole). Place on individual floured parchment squares; cover and rest 30 minutes.
5. Heat 1 L vegetable oil to 180°C. Lower 3 rings in on parchment; remove paper with tongs. Fry 60-75 seconds a side until golden with a pale ring. Drain on rack.
6. Melt glaze butter on medium heat 3 minutes until brown-flecked and nutty; whisk in icing sugar, milk, vanilla and salt off heat.
7. Dip warm tops in glaze; set 10 minutes. Dough can prove overnight in fridge at 4°C."""


def main() -> None:
    # Gate self-check: the sealed scorer only accepts 1-1000 characters.
    n_chars = len(RECIPE)
    n_bytes = len(RECIPE.encode("utf-8"))
    if not 1 <= n_chars <= 1000:
        raise SystemExit(f"recipe is {n_chars} chars, outside the 1-1000 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"Wrote {path}: {n_chars} chars, {n_bytes} bytes")


if __name__ == "__main__":
    main()
