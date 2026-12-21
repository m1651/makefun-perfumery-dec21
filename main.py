#!/usr/bin/env python3
"""Write a short inspired-by perfume recipe to /output/entry.txt."""

import os

RECIPE = """Good Girl, Inspired: Kitchen Perfumery (30 g)

Use cosmetic-grade oils/absolutes, not food flavouring. Weigh into the bottle on a tared 0.01 g scale:
perfumer's alcohol 24.00 g
vanilla 1.20 g; tonka bean 0.90 g; cacao 0.45 g
tuberose 1.35 g; jasmine sambac 0.90 g; coffee 0.75 g; almond 0.45 g
Total 30.00 g (20% fragrance): creamy tuberose-jasmine heart, coffee-cacao middle, sweet almond-tonka-vanilla base.

Method: Wear gloves, keep away from flames, and label a dark glass bottle, dated. Add the alcohol, then vanilla, tonka bean, cacao, tuberose, jasmine sambac, coffee and almond in that order, swirling after each. Cap.
Macerate/cure 4 weeks in a cool, dark cupboard, shaking daily in week 1, then weekly. Rest 2 days, then decant to a spray bottle, leaving sediment behind.

Safety: Patch-test one spray inside the elbow; wait 24 hours before wearing. Wash off and stop if it itches, burns or reddens. Avoid eyes, broken skin and sun on sprayed skin. Never ingest; keep from children.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
