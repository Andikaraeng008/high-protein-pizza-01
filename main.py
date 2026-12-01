"""Pitch the 1 kg High-Protein Pizza. One short written pitch.

The pitch is a fixed constant: same output on every run.
"""

import os

TEXT = "Stop choosing between pizza and protein. This 1 kg pizza packs 148 grams of it: a crust of 250 grams of cottage cheese, two eggs and flour, 200 grams of shredded chicken, 150 grams of mozzarella, tomato sauce with garlic, baked at 220C for 18 minutes. One quarter is 37 grams of protein. The crust crunches, the cheese stretches, and the only diet food here is the empty box afterwards."


def main():
    if not 1 <= len(TEXT) <= 600:
        raise ValueError("pitch is %d characters, outside the 1-600 gate" % len(TEXT))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
