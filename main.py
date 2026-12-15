"""Write the Kitchen Perfumery entry (30.0 g total: 4.5 g oils + 25.5 g alcohol)."""

import os

ENTRY = """Kitchen Perfumery: Inspired by La Vie Est Belle — original, from public notes only, not the proprietary formula. Makes 30 g at 15%: fruity top, powdery floral heart, sweet gourmand base.

Weigh (0.1 g scale; fragrance oils/absolutes):
Top: blackcurrant 0.3 g, pear 0.4 g.
Heart: iris 0.5 g, jasmine 0.6 g, orange blossom 0.4 g.
Base: praline 0.7 g, vanilla 0.8 g, patchouli 0.3 g, tonka bean 0.5 g.
Perfumer's alcohol 25.5 g. Total 30.0 g.

Mix: tare a glass bottle on the scale. Add base, heart, then top oils, swirling after each. Add alcohol, cap, shake 30s until clear.
Macerate: rest dark and cool 2 weeks, shaking daily the first week. Spray, wait 10 minutes, judge; rest another week if sharp.
Patch test: dab a drop on your inner elbow, wait 24h; skip it if skin reddens or itches.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
