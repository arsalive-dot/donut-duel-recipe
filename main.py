"""Donut Duel entry: writes a complete, beginner-proof donut recipe to /output/entry.txt."""

import os

RECIPE = """Brown-Butter Brioche Donuts (makes 8)

Dough: 300g strong white flour, 7g instant yeast, 40g caster sugar, 5g fine salt, 120ml warm whole milk (35C), 1 large egg, 40g soft unsalted butter, 1 tsp vanilla extract.
Glaze: 60g unsalted butter, 120g icing sugar, 2 tbsp milk, 1/2 tsp vanilla extract, pinch of salt.
Frying: 1L sunflower oil.

1. Mix flour, yeast, sugar, salt. Add milk, egg, vanilla; knead 5 min until smooth.
2. Knead in butter gradually, 5 min, until soft and elastic.
3. Cover; prove 1 hour until doubled.
4. Roll out 1.5cm thick. Cut 8 rings (8cm cutter, 3cm hole). Rest 30 min until puffy.
5. Heat oil to 175C. Fry 2-3 at a time, 60-75 sec per side, until deep golden.
6. Drain on paper 2 min.
7. Melt glaze butter until nutty brown, 3 min. Whisk in icing sugar, milk, vanilla, salt.
8. Dip warm donuts top-down into glaze. Set 10 min. Best eaten same day.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
