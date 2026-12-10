"""Brown-butter vanilla cake donuts for make.fun's Donut Duel.

Writes one complete, beginner-proof donut recipe to /output/entry.txt.
The recipe is a fixed text, so every run writes exactly the same bytes.
"""

from pathlib import Path

RECIPE = """Brown-Butter Vanilla Cake Donuts (makes 8)

Dough: 200g plain flour, 100g caster sugar, 2 tsp baking powder, 1/2 tsp fine salt, 1/4 tsp ground nutmeg, 1 egg, 120ml whole milk, 30g brown butter (melted, cooled), 1 tsp vanilla extract.
Glaze: 120g icing sugar, 2 tbsp milk, 1/2 tsp vanilla extract, pinch of salt.

1. Whisk flour, sugar, baking powder, salt and nutmeg in a large bowl.
2. In a second bowl, whisk egg, milk, brown butter and vanilla.
3. Pour wet into dry; stir just until no dry flour shows, about 20 strokes. Rest 10 minutes.
4. Heat 5 cm of oil in a deep pan to 175°C. With floured hands, roll dough into 8 balls, poke a hole in each and stretch to a 7 cm ring.
5. Fry 2 at a time, 2 minutes a side, until deep gold. If one browns too fast, turn the heat down. Drain on paper; cool 5 minutes.
6. Whisk glaze until smooth. Dip each donut top-side down, twist and lift. Set 5 minutes. Eat the same day. Keep leftovers in an airtight box overnight."""

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not text.strip():
        raise SystemExit("recipe is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"recipe is {len(text)} chars, over the {MAX_CHARS} cap")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
