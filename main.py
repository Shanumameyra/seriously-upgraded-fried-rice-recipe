#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun program/v1 entry.

Writes one complete fried rice recipe (<=1000 chars, UTF-8) to
/output/entry.txt. Deterministic and offline: the text is a fixed
constant, no network, no randomness, no input files.
"""

import os
import sys

RECIPE = (
    "GOLDEN CHILLI-CRUNCH FRIED RICE (serves 2) - chilli crisp + brown "
    "butter in last: smoky, nutty, crunchy.\n"
    "SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster, 1 tsp Shaoxing, "
    "1/2 tsp sugar, pinch white pepper.\n"
    "NEED: 3 cups cold day-old rice; 150g chicken; 2 eggs; 1 cup peas & "
    "carrots; 4 garlic cloves; 3 spring onions; 1 tsp ginger; 1 tbsp "
    "chilli crisp; 1 tbsp butter.\n"
    "COOK: 1. Wok hottest 2 min, smoking; 1 tbsp oil. 2. Chicken 3 min, "
    "golden; aside. 3. Eggs 30 sec; aside. 4. Garlic, ginger, onion whites "
    "30 sec. 5. Rice in, press flat, char 1 min, toss, repeat. 6. Sauce "
    "round the rim, toss 1 min. 7. All back, toss 1 min. 8. Off heat, fold "
    "in butter + chilli crisp.\n"
)

RECIPE += (
    "VARIATIONS: 1) Kimchi: kimchi for chicken, 1 tbsp gochujang in sauce. "
    "2) Prawn-pineapple: prawns, 1/2 cup pineapple, lime.\n"
    "TIPS: 1) Cold day-old rice only - fresh rice clumps. 2) Wok ripping "
    "hot, small batches; crowded wok steams, never chars. 3) Sauce round "
    "the rim, not on rice - sizzles to wok-hei smoke, never soaks grains."
)


def main() -> int:
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        print(f"gate fail: {len(text)} chars", file=sys.stderr)
        return 1
    text.encode("utf-8")  # gate: must be valid UTF-8
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
