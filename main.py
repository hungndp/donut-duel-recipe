#!/usr/bin/env python3
"""Donut Duel v2 entry: Brown-Butter Cinnamon Ring Donuts.

Writes one complete donut recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Exact amounts for dough and glaze,
timed steps with temperatures, and the beginner failure-points
pre-empted: hand-vs-mixer knead times, poke test, scrap re-roll,
parchment handling, oil depth and reheat between batches, sifted
icing sugar. Standard library only, deterministic.
"""

import os

RECIPE = """Brown-Butter Cinnamon Ring Donuts - makes 12

Dough: 500 g bread flour, 7 g instant yeast, 60 g sugar, 8 g salt, 2 eggs (100 g), 200 ml milk at 35°C, 60 g soft butter.
Glaze: 60 g butter, 150 g icing sugar, 45 ml milk, 1 tsp vanilla, 2 g cinnamon, 1 g salt.

1. Mix flour, yeast, sugar, salt. Add eggs, milk; knead 8 min (12 by hand) until smooth.
2. Knead in butter bit by bit, 5 min more, until glossy, springy.
3. Cover; prove 60-90 min at 21-24°C until doubled; a poke springs back slowly.
4. Roll 1 cm thick; cut 12 rings (8 cm cutter, 3 cm hole), re-rolling scraps once. Rest on floured parchment squares, covered, 30 min.
5. Heat 1 L oil (5 cm deep) to 180°C. Lower 3 rings in on parchment; remove paper with tongs. Fry 60-75 sec a side until golden with a pale ring. Drain; return oil to 180°C between batches.
6. Brown glaze butter on medium heat 3 min until nutty, brown-flecked; off heat whisk in sifted sugar, milk, vanilla, cinnamon, salt.
7. Dip warm tops in glaze; set 10 min."""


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
