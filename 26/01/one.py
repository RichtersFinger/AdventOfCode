"""Advent of Code 2026 - Day 1: Dusty Shed"""

import sys
from pathlib import Path
from functools import reduce

bins = {}
for item in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    if item not in bins:
        bins[item] = 0
    bins[item] += 1

top3 = sorted(bins, key=bins.get)[-3:]
bottom3 = sorted(bins, key=bins.get)[:3]

print("top 3:", reduce(lambda x, y: x * y, map(int, top3), 1))
print("bottom 3:", reduce(lambda x, y: x * y, map(int, bottom3), 1))
