#!/usr/bin/env python3
"""The 10-Minute Egg-in-a-Hole Stack.

Entry for make.fun's "Fridge Raid Breakfast: The $5 Student Recipe Contest".
Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
/output/entry.txt, then to entry.txt next to this script, and prints it.
No external dependencies, fully deterministic: same output every run.
Cooking note: about 7-8 minutes active cooking in one pan, plus plating.
Protein note: ~40g per serving comes from 2 eggs, Greek yogurt, and cheddar.
"""

import os

RECIPE = """The 10-Minute Egg-in-a-Hole Stack

10 minutes, one pan, one hob, ~40g protein, ~$1.20 a serving.

Ingredients
- 2 slices bread
- 2 eggs
- 1 tbsp butter
- 30g cheddar, grated
- 150g Greek yogurt
- 1 small garlic clove, minced
- 1 cup frozen mixed vegetables
- Salt and pepper
- Pinch of chilli flakes (optional)

Steps
1. Melt the butter in a pan over medium heat.
2. Cut a hole in each bread slice, lay them in the pan, and crack an egg into each hole.
3. Cook 3-4 minutes until the egg white sets, then flip once.
4. Scatter cheddar over the top, cover the pan, and cook 1 minute until melted.
5. Push the bread aside and stir-fry the vegetables in the same pan for 2 minutes; season with salt and pepper.
6. Stir the garlic into the yogurt. Serve hot with a spoonful of garlicky yogurt and a pinch of chilli flakes on the side.

~40g protein per serving for about $1.20 - crispy bread, runny yolk, melty cheese, cool garlicky yogurt.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    candidates = [
        os.path.join(out_dir, "entry.txt"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    ]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECIPE)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any location")
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
