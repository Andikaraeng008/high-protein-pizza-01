"""One-line pitch for the 1 kg high-protein pizza bounty.

Writes the fixed pitch text to the output directory on every run.
No randomness, no input: the output is identical every time.
"""

import os

PITCH = "This is a whole kilo of pizza with 148 grams of protein, and it tastes like cheating. The crust is 250 grams of cottage cheese, two eggs and flour, piled with 200 grams of shredded chicken and 150 grams of mozzarella over tomato sauce with garlic, baked at 220C for 18 minutes until the edges go golden and the cheese pulls in strings. One quarter alone is 37 grams of protein, the crust crunches, the garlic hits first, and the only diet food in the room is the empty box afterwards."


def emit():
    size = len(PITCH)
    if size < 1 or size > 600:
        raise SystemExit("pitch length %d outside gate 1-600" % size)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    target = os.path.join(outdir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    emit()
