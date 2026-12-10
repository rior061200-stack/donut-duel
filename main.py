# SPDX-License-Identifier: MIT
"""Donut Duel entry: Brown-Butter Glazed Yeast Donuts.

Writes one complete donut recipe (exact amounts, steps with times and
temperatures, and a glaze) to /output/entry.txt.
"""
import os

RECIPE = (
    "Brown-Butter Glazed Yeast Donuts — 12 donuts, 2h 15m.\n"
    "Dough: 500g bread flour, 240ml whole milk at 38°C, 75g sugar, 7g instant yeast, 8g salt, 2 eggs (100g), 60g soft butter.\n"
    "Glaze: 60g butter, 120g icing sugar, 30ml milk, 5ml vanilla, 1g salt.\n"
    "1. Whisk milk, sugar, yeast; rest 5 min until foamy.\n"
    "2. Mix in flour, salt, eggs; knead 8 min.\n"
    "3. Knead in butter 3 min until smooth.\n"
    "4. Rise 60 min at 26°C until doubled.\n"
    "5. Roll 1.5cm thick; cut 12 rings, 8cm cutter, 3cm hole.\n"
    "6. Proof 30 min until puffy.\n"
    "7. Fry in 1L oil, 5cm deep, at 175°C, 70 sec per side, until golden.\n"
    "8. Drain 2 min on a rack.\n"
    "9. Brown butter 4 min until nutty; cool 2 min; whisk with sugar, milk, vanilla, salt; dip tops while warm; set 10 min."
)

# The gate requires UTF-8 text of 1-1000 characters, not only whitespace.
if not (1 <= len(RECIPE) <= 1000) or not RECIPE.strip():
    raise SystemExit(f"entry must be 1-1000 characters, got {len(RECIPE)}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
