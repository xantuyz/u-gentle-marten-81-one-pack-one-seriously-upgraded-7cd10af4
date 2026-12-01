"""One Pack Bowl entry generator.

Writes the "Garlic-Lime Noodle Bowl" recipe to entry.txt: exactly one pack
of instant noodles, upgraded with a garlic-lime broth, chicken, veg and a
6.5-minute egg. The recipe text is fixed in RECIPE and must stay within the
competition limit of 1-1000 ASCII characters; the asserts below guard that
contract before anything is written.
"""

import os
import sys

RECIPE = """Garlic-Lime Noodle Bowl

Broth: 1 pack instant noodles, keep seasoning, 2 garlic cloves, 1 shallot, 1 tsp tomato paste, 1 tbsp chilli sauce, 1/2 lime.
Protein: 80 g shredded chicken.
Veg: 1 bok choy, 40 g shredded carrot.
Egg: 1 egg, 6.5 min boil.
Toppings: 1 tbsp fried shallot, 1 spring onion, 1 chilli.

1. Boil egg 6.5 min in 500 ml water; cool, peel, halve.
2. Drain pan; fry garlic and shallot in 1 tsp oil, medium, 1 min.
3. Add 500 ml water, seasoning, tomato paste, chilli sauce; boil.
4. Add noodles; cook on medium, 1 min less than pack says.
5. Add bok choy and carrot, last 30 seconds.
6. Bowl noodles, pour broth over, add chicken, egg, toppings, squeeze lime.

Variations: Smoky: swap chilli sauce for 1 tsp gochujang + 1/2 tsp smoked paprika. Veggie: swap chicken for 80 g fried tofu + 1 tsp soy sauce in broth.

Tips: Cook noodles 1 min short; hot broth finishes them. Lift noodles, pour broth over. Squeeze lime last, never cook it."""


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    assert RECIPE.isascii(), "recipe must be ASCII"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
