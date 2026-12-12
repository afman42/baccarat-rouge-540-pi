import os


ENTRY_TEXT = """Baccarat Rouge 540-inspired DIY (original blend, not the commercial formula) — 20 ml eau de parfum.
From a perfumery supplier (Creating Perfume, Pell Wall): 10% dilutions in perfumer's alcohol of jasmine sambac, amberwood, synthetic ambergris, fir balsam, ethyl maltol (sugar-cane sweetness), ambroxan, oakmoss; saffron absolute 1%; Atlas cedar oil; 190-proof perfumer's alcohol, glass vial, droppers.
Concentrate, 60 drops (~3 ml): TOP saffron 4, jasmine 8; HEART amberwood 12, ambergris 8; BASE fir balsam 4, cedar 3, ethyl maltol 6, ambroxan 12, oakmoss 3.
Mix base to top in glass: ambroxan, oakmoss, ethyl maltol, cedar, fir balsam, ambergris, amberwood, jasmine, saffron last. Shake 30 seconds, rest 7 days dark, shaking daily. Add 17 ml alcohol (3/20 ml = 15% eau de parfum). Macerate 4 weeks cool/dark, shaking every few days; strip-test weekly, decant to labelled spray.
Wear 1–2 sprays on pulse points, don't rub. Patch-test inside elbow 24 h; stop if irritated. Flammable—no flames/heat; mix ventilated, gloves on, avoid eyes/broken skin, never ingest. Store upright, cool, dark, away from children/pets."""


def write_entry():
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 1200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
        output.write(text)


if __name__ == "__main__":
    write_entry()
