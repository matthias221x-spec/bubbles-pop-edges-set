#!/usr/bin/env python3
"""One line a cook can follow tonight.

Tall pancakes are a ratio problem before they are a talent problem:
more flour than buttermilk, two leaveners because the buttermilk's
acid wakes the soda while the powder does the steady lifting.
The rest hydrates the flour so the lumps relax instead of toughening,
medium-low heat buys the centre time to set before the crust darkens,
and the popped bubbles are the clock: flip then, and never press the
air back out of the stack you just built.
"""

import os

DRY = "Whisk 1c flour, 1T sugar, 2t baking powder, ½t soda+salt"
WET = "fold in ¾c buttermilk, 1 egg, 2T melted butter, lumps ok"
REST_AND_HEAT = "rest 10 min; med-low buttered pan"
FLIP = "flip when bubbles pop, edges set; never press"
LIMIT = 200
REQUIRED_CUES = ("buttermilk", "baking powder", "rest 10 min", "bubbles pop")


def recipe() -> str:
    line = "; ".join((DRY, WET, REST_AND_HEAT, FLIP)) + "."
    if not 1 <= len(line) <= LIMIT:
        raise ValueError("recipe out of bounds: %d chars" % len(line))
    if "\n" in line or line.count(".") != 1:
        raise ValueError("one line, one sentence, nothing after it")
    missing = [cue for cue in REQUIRED_CUES if cue not in line]
    if missing:
        raise ValueError("recipe lost its cues: %s" % ", ".join(missing))
    return line


def deliver(text: str) -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    line = recipe()
    deliver(line)
    print(line)
