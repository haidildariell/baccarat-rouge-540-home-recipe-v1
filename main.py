"""Write the home-recipe entry text to /output/entry.txt."""

import os

ENTRY = """Baccarat Rouge 540 at home (10 g concentrate -> ~50 ml, 24% by weight)
Weigh on a 0.01 g scale, base first: Iso E Super 3.0 g (amberwood body), Ambroxan 0.6 g, ethyl maltol 0.15 g (sugar-cane sweetness), Virginia cedarwood 0.5 g, fir balsam absolute 0.3 g, oakmoss absolute 10% in DPG 0.45 g. Heart: Hedione 2.5 g, ambergris accord 1.5 g. Top: safranal 5% in DPG 0.6 g (saffron), jasmine absolute 10% in DPG 0.4 g. Total 5.0+4.0+1.0=10.0 g.
Stir base in glass until Ambroxan dissolves (warm ~40C water bath if slow), add heart, then top. Into a 50 ml spray bottle add 32 g (~40 ml) 95% perfumer's alcohol, shake 30 s, label the date.
Macerate 3 weeks dark at 18-22C, shake weekly. Settle test: spray strip + wrist; ready when saffron leads the first 10 min and at 15 min maltol reads sugar-dusted amber, not candy - if candy wins, rest 1 week, retest.
Wear 2-3 sprays (neck, chest, one wrist; don't rub). Patch-test 48 h (oakmoss). Store upright, dark, under 25C."""


MIN_CHARS = 1
MAX_CHARS = 1000
PRIMARY_DIR = "/output"
FALLBACK_DIR = "output"


def write_entry(text, directory):
    """Write text as UTF-8 entry.txt inside directory; return the path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main():
    text = ENTRY.strip()
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    try:
        path = write_entry(text, PRIMARY_DIR)
    except OSError:
        path = write_entry(text, FALLBACK_DIR)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
