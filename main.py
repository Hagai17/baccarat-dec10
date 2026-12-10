"""Write a DIY Baccarat Rouge 540-inspired home recipe to /output/entry.txt.

Deterministic: no clock, randomness, or network. The formula is an original
inspired-by blend built from the public note list, not the commercial recipe.

Arithmetic check (20 drops = 1 ml):
  fragrance drops 3+4+8+5+6+3+4+6+1 = 40 drops = 2.00 ml concentrate
  2.00 ml concentrate + 8.00 ml perfumer's alcohol = 10.00 ml at 20% strength
  oakmoss is a 10% dilution, so 1 drop (0.05 ml) carries 0.005 ml neat
  oakmoss = 0.05% of the finished 10 ml bottle.
"""

import os

ENTRY = """Saffron-Amber Home Blend (10 ml; inspired-by, not the original formula)
From a perfumery supplier (e.g. Pell Wall) buy: saffron oil, jasmine absolute, amberwood oil, ambergris-type oil, ambroxan 10% solution, fir balsam, cedarwood oil, ethyl-maltol 10% solution (sugar-cane accord), oakmoss 10% dilution, perfumer's alcohol, dropper bottle.
Amberwood is the spine; saffron only an accent, else medicinal. Mix 40 drops concentrate (20 drops=1 ml, so 2 ml), base first: ambroxan 6, oakmoss 1, cedar 4, fir balsam 3, amberwood 8, ambergris-type 5, ethyl maltol 6; then jasmine 4, saffron 3 last. Rest 48 hours, add 8 ml alcohol: 10 ml at 20%. Cap, shake, label/date it.
Macerate 3-4 weeks dark, shaking daily week one; settled when saffron softens and sweet amber, not alcohol, leads on a blotter. Coffee-filter only if cloudy.
Wear 1 drop per wrist or 2 sprays, unrubbed. Patch-test inside elbow 24 hours first; keep off broken skin, oakmoss this low. Store cool, dark, upright; use in 6-12 months."""


def main() -> None:
    text = ENTRY.strip()
    # Gate from competition.yaml: UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside gate"
    assert text.strip(), "entry is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
