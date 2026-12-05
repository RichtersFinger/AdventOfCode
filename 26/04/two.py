"""Advent of Code 2026 - Day 4: Perilous Pier, Part 2"""

import one

if __name__ == "__main__":
    sequence = one.calculate(list("".join(one.barcodes)))

    print(len(sequence), "".join(sequence))
