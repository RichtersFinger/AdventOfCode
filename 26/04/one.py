"""Advent of Code 2026 - Day 4: Perilous Pier, Part 1

Observations:
* every barcode must be completed using only the visible/non "?"-instructions
  of that barcode
* a minimal sequence must at least contain as many as visible/non "?"-
  instructions in the code
* we can search for the shortest repeating sequence by looping over the allowed
  sequence periods (e.g., 3, 4, 5, ... for ??bg?v??) and finding constraints
  (through comparison of the repeated pattern with the expected barcode); if we
  find a sequence without conflicts we can fill in the remaining blanks
  arbitrarily
"""

import sys
from pathlib import Path

barcodes = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()


def calculate(barcode: list[str]) -> list[str]:
    """Returns shortest sequence to repeat for full barcode instructions."""
    n = len(barcode)
    p0 = len(set(filter(lambda i: i != "?", barcode)))

    if p0 == 0:
        return ["r"]

    for p in range(p0, n + 1):
        candidate = barcode[:p]
        match = True
        for index in range(n):
            if barcode[index] == "?":
                continue
            if candidate[index % p] == "?":
                candidate[index % p] = barcode[index]
            if barcode[index] != candidate[index % p]:
                match = False
                break
        if match:
            return candidate


if __name__ == "__main__":
    sequences = []
    for b in map(list, barcodes):
        sequences.append(calculate(b))

    print(sum(map(len, sequences)))
