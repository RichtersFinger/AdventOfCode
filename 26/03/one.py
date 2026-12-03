"""Advent of Code 2026 - Day 3: Foggy Forest, Part 1"""

import sys
from pathlib import Path

data = [
    list(map(lambda c: not c == ord("."), row))
    for row in Path(sys.argv[1]).read_bytes().splitlines()
]

count = 0
for rowi, row in enumerate(data):
    # find top left corner
    for tli, tl in enumerate(row):
        if not tl:
            continue
        # find top right corner
        for tri, tr in enumerate(row[tli + 1:], tli + 1):
            if not tr:
                continue
            # check square
            edge = tri - tli
            try:
                if data[rowi + edge][tli] and data[rowi + edge][tri]:
                    count += 1
            except IndexError:
                continue

print(count)
