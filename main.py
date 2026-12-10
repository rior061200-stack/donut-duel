#!/usr/bin/env python3
"""Donut Duel entry — Brown-Butter Glazed Yeast Donuts.

Writes the competition entry text to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

RECIPE = """Brown-Butter Glazed Yeast Donuts — 12 donuts, 2h 15m.
Dough: 500g bread flour, 240ml whole milk at 38°C, 75g sugar, 7g instant yeast, 8g salt, 2 eggs (100g), 60g soft butter.
Glaze: 60g butter, 120g icing sugar, 30ml milk, 5ml vanilla, 1g salt.
1. Whisk milk, sugar, yeast; rest 5 min until foamy.
2. Mix in flour, salt, eggs; knead 8 min.
3. Knead in butter 3 min until smooth.
4. Rise 60 min at 26°C until doubled.
5. Roll 1.5cm thick; cut 12 rings, 8cm cutter, 3cm hole.
6. Proof 30 min until puffy.
7. Fry in 1L oil, 5cm deep, at 175°C, 70 sec per side, until golden.
8. Drain 2 min on a rack.
9. Brown butter 4 min until nutty; cool 2 min; whisk with sugar, milk, vanilla, salt; dip tops while warm; set 10 min."""


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(
            f"Entry must be 1-1000 characters, got {len(RECIPE)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RECIPE, encoding="utf-8")
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
