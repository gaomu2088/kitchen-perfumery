"""Write the kitchen perfumery recipe to the output directory.

Running this script writes entry.txt to /output/, or to
$OUTPUT_DIR when that environment variable is set.
"""

import os

ENTRY = (
    "Midnight Kitchen No. 9 — a beginner room-spray inspired by "
    "black coffee, jasmine and vanilla.\n"
    "You need: 6 g cracked coffee beans, 1 g pink peppercorns, "
    "90 g hot water, 5 g vanilla extract, 5 g pear juice, "
    "1 g jasmine water, a jar, a strainer and a spray bottle.\n"
    "Steep coffee and pepper in hot water 20 minutes. Strain into "
    "the jar, stir in vanilla, pear and jasmine. Seal and rest "
    "48 hours in a cool, dark place; shake before use.\n"
    "Safety: room spray only — do not drink, do not apply to skin, "
    "keep away from eyes and flames, and test on fabric first."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
