#!/usr/bin/env python3
"""Mala Brown-Butter Fried Rice — make.fun entry generator.

Writes one complete fried-rice recipe to /output/entry.txt.
Deterministic: the output is a fixed text, identical on every run.
Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
"""

import os

RECIPE = (
    "Mala Brown-Butter Fried Rice\n"
    "\n"
    "SAUCE: 15ml light soy, 5ml dark soy, 10ml Shaoxing wine, 5g sugar.\n"
    "REST: 300g cold day-old rice; 2 eggs beaten with salt; 100g diced "
    "char siu; 50g peas; 2 spring onions; 3 garlic cloves + 10g ginger, "
    "minced; 15ml oil.\n"
    "\n"
    "1. Wok on full flame till smoking; 5ml oil in, eggs in, scramble "
    "20 sec, remove.\n"
    "2. The last 5ml oil; garlic, ginger 30 sec, char siu and peas 1 min.\n"
    "3. Rice in, press flat, sit 30 sec, toss 2 min till separate.\n"
    "4. Sauce round the hot edge, not the rice; toss 1 min till stained.\n"
    "5. Off heat, melt 15g butter + 1 tsp Sichuan pepper, 30 sec till "
    "nutty; pour over, toss in eggs and onions.\n"
    "\n"
    "VARIATIONS: prawns \u2014 100g, 90 sec, for char siu. Meat-free \u2014 "
    "100g smoked tofu, 50g mushrooms.\n"
    "\n"
    "TIPS \u2014 separate, smoky, never soggy: (1) Fresh rice steams, not "
    "fries: spread out, chill uncovered 1 hour. (2) Clumps: toss cold rice "
    "in 5ml oil first; it coats each grain. (3) No smoke, no wok hei: wait "
    "for smoke \u2014 oil in a cool wok steams the rice.\n"
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1 to 1000 characters.
    # Verified arithmetic in the text: sauce 15+5+10 = 30ml; oil 5 (toss)
    # + 5 (eggs) + 5 (aromatics) = 15ml; butter 15g.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
