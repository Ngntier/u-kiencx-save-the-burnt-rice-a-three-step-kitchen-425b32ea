"""Three-step rescue for the unburnt top of a scorched rice pot."""

import os

STEPS = [
    "1. Off heat, lid on, pot on a damp towel 2 minutes: cooking stops, steam frees the top.",
    "2. Spoon only pale rice into a warm bowl, stopping a finger above the crust; never scrape.",
    "3. Fluff with the spoon edge, dry towel over bowl 3 minutes to catch smoky steam, serve.",
]


# Damp towel cools the pot base; the later dry towel traps smoky steam.
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write("\n".join(STEPS) + "\n")


if __name__ == "__main__":
    main()
