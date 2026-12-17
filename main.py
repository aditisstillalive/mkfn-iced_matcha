"""Iced matcha latte recipe card: writes one gram-precise recipe to /output/entry.txt.

Candidate angles considered (judge brief: on-subject > clear grams > short >
whisk/layer order > one accurate tip):
  1. classic 2 g : 60 g water, 150 g milk, syrup in milk, matcha floated on top  <- chosen
  2. "double-shot" 4 g matcha                           (too strong, not balanced)
  3. milk-first cold whisk in a jar                     (no real whisking step)
  4. honey sweetener                                    (does not dissolve cold)
  5. sweetener in the matcha shot                       (breaks the layer)
  6. ratio-only card without steps                      (fails criterion 4)
  7. oat milk + vanilla                                 (extra ingredient)
  8. temperature-only tip, 70 C                         (less accurate than 75-80 C range)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CAP = 500  # gate: 1..500 UTF-8 characters

# grams for one 12 oz (about 350 ml) glass
MATCHA = 2
WATER = 60
MILK = 150
SYRUP = 10
ICE = 100
WATER_C = 75


def recipe() -> str:
    ratio = WATER // MATCHA
    lines = [
        f"Iced Matcha Latte, 1 glass",
        f"{MATCHA} g ceremonial matcha, {WATER} g water at {WATER_C}C, "
        f"{MILK} g cold milk, {SYRUP} g simple syrup, {ICE} g ice",
        f"1. Sift matcha into a bowl, add the {WATER_C}C water.",
        "2. Whisk in a fast W zigzag for 20 s until frothy, no lumps.",
        "3. Stir syrup into milk in a glass, fill with ice.",
        "4. Pour matcha slowly over a spoon onto the ice so it floats as a green layer. "
        "Stir before drinking.",
        f"Tip: keep water {WATER_C}-80C and matcha:water 1:{ratio}; boiling water turns matcha bitter.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    text = recipe()
    assert 1 <= len(text) <= CAP and text.strip(), len(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
