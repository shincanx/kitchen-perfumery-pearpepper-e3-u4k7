"""Pear Over Black Coffee: a kitchen-perfumery formula in twenty grams.

This entry was designed around a simple tension: black coffee is heavy,
bitter and roasted, while pear is pale, watery and gone in minutes.
Putting them together in one bottle risks a sweet coffee syrup, which
is exactly what this formula tries to avoid. The coffee absolute is the
anchor at 2.2 grams, the largest aromatic dose, so the opening reads
dark before anything pretty arrives. Patchouli and cedarwood sit under
it as dry wood and earth, extending the coffee's bitterness instead of
softening it with sugar. Vanilla absolute is present, but measured so
it rounds the edges rather than turning the blend into a dessert.
Jasmine and orange blossom supply the floral heart: white, slightly
indolic, and bright enough to lift the base without fighting it.
The pear accord, at under a gram, is deliberately a flash, not a
pillar; it should sparkle in the first minutes and then hand the stage
back to coffee and wood. Pink pepper gives that flash a dry sparkle,
the way a twist of pepper wakes up a cup rather than sweetening it.
The method matters as much as the weights. The dark materials are
dissolved first in half the alcohol until the liquid is fully dark,
so the base is homogeneous before any delicate material arrives.
Vanilla and jasmine join that dark half and meld into it. Separately,
the orange blossom, pear and pink pepper are whisked into the
remaining alcohol, keeping the volatile top notes away from the
heaviest absolutes until the last moment. Marrying the two halves
slowly, rather than dumping everything together, lets the fruit sit
above the coffee in the finished scent instead of dissolving into it.
Maceration runs ten days in the dark with daily shaking, followed by
five untouched days of curing, then filtration for clarity. Safety is
part of the recipe, not an afterthought: patch-test inside the elbow
and wait a full day, keep the liquid away from eyes and broken skin,
and remember that perfumer's alcohol is flammable, so the bottle
stays far from open flame throughout the whole process. On skin the
arc should read in three acts: pear and pepper first, white flowers
second, then a long bitter coffee-wood drydown that stays dry.
"""

import os
from pathlib import Path

ENTRY = "Pear Over Black Coffee (20g). Weigh: coffee absolute 2.2g, vanilla absolute 1.7g, jasmine absolute 0.8g, orange blossom absolute 0.8g, pear accord 0.9g, pink pepper oil 0.4g, patchouli oil 1.0g, cedarwood oil 1.2g, perfumer's alcohol 11.0g. Stir coffee, patchouli and cedar into half the alcohol until fully dark; add vanilla and jasmine; whisk orange blossom, pear and pink pepper into the remaining alcohol separately, then marry the two halves slowly so the fruit sparkles above the coffee instead of sweetening it. Cap, shake 20 seconds. Macerate 10 days dark and cool, shaking daily, then cure 5 more days untouched and filter. Bitter coffee anchors, vanilla rounds, pear only flashes at the start. Patch-test inside the elbow, wait 24 hours; avoid eyes, broken skin and open flame."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
