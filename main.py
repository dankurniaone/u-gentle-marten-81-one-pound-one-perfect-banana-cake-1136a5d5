"""One Pound, One Perfect Banana Cake entry.

Writes the recipe text to /output/entry.txt.
Stdlib only, no network, no third-party packages.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.txt")

RECIPE = """Five-Pound Banana Cake, Two Loaves
1 lb (454 g) each: plain flour, butter, sugar, eggs (9), very ripe bananas (4, skins black).
Oven 175C (350F), middle rack. Line two 9x5-inch loaf tins. Brown the butter 5 minutes till it smells nutty, it burns fast, cool 10 minutes. Mash bananas with 1 tsp vanilla. Whisk the cooled butter and sugar 2 minutes, add eggs one by one, then flour, 2 tsp baking powder, 1 tsp bicarb, 1/2 tsp salt, then bananas. Divide between tins. Bake 55-60 minutes; a skewer must come out clean, the tops spring back, the edges pull away. Rest 15 minutes in the tins. The crumb stays damp for days and the crust smells of toffee.
Variations: fold in 100 g toasted pecans and 1 tsp bourbon; or swirl 100 g Nutella through the batter before baking.
Tips: room-temperature eggs or the batter curdles. Black bananas carry the flavour; yellow ones will not. Do not open the oven before 45 minutes or the middle sinks, and do not overmix after the flour or the crumb toughens."""

MAX_CHARS = 1000


def main():
    text = RECIPE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"recipe is {len(text)} chars"
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {DEST} ({len(text)} chars)")


if __name__ == "__main__":
    main()
