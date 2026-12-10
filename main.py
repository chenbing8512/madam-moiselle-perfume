#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume - make.fun bounty entry.

The program writes one short DIY recipe for making Madam Moiselle
perfume at home to /output/entry.txt: an original 'inspired by'
recreation from the public notes, with ingredients, proportions,
maceration steps and a safety note, under 280 characters. The recipe
is a constant in this file: no input is read, no network is used,
and every run writes the same text, byte for byte.
"""

import os

TEXT = (
    "Simmer-free blend: 10ml jojoba oil, 8 drops sweet orange, 4 bergamot, "
    "3 rose absolute, 2 ylang ylang, 2 patchouli, 2 vanilla; macerate 2 "
    "weeks, shake daily, patch-test on skin first."
)


def main():
    # Gate: one text, 1-280 characters.
    assert 1 <= len(TEXT) <= 280, "recipe must be 1-280 characters"
    assert TEXT == TEXT.strip(), "recipe must not have surrounding whitespace"
    assert "patch-test" in TEXT, "recipe must keep its safety note"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
