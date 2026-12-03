#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe (exact amounts, steps with times and
heat, two variations, three tips) to /output/entry.txt.
"""

import os

RECIPE = (
    # 991 characters: inside the 1-1000 character gate.
    "THE GOLDEN 90-SECOND OMELETTE — serves 1\n"
    "\n"
    "You need: 3 large eggs, 1 tbsp cold butter, 2 tbsp grated Gruyère, "
    "1 tbsp chopped chives, 1 tbsp cream, salt, pepper.\n"
    "\n"
    "1. Crack eggs into a bowl with the cream, salt and pepper. Beat with a "
    "fork 20 seconds until just mixed — streaks are fine.\n"
    "2. Melt butter in a 20 cm non-stick pan over medium heat, 30 seconds, "
    "until foaming but not brown.\n"
    "3. Pour in the eggs. Stir slowly with a spatula 20 seconds, pulling the "
    "edges to the centre.\n"
    "4. While the top is still glossy, scatter cheese and chives, fold in "
    "thirds, slide onto a warm plate. Pan time: 90 seconds.\n"
    "\n"
    "VARIATIONS\n"
    "— Smoky Spanish: swap Gruyère for 30 g diced chorizo and a pinch of "
    "smoked paprika.\n"
    "— Garden green: swap chives for 30 g wilted spinach, 2 tbsp crumbled "
    "goat's cheese and lemon zest.\n"
    "\n"
    "TIPS\n"
    "1. Fridge-cold eggs set slower and stay tender.\n"
    "2. Pull the pan off the heat 10 seconds early — the eggs finish cooking "
    "on the plate.\n"
    "3. Never press it flat — trapped steam keeps it fluffy.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
