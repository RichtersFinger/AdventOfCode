"""Advent of Code 2026 - Day 3: Foggy Forest, Part 2"""

import sys
from pathlib import Path

data = [
    list(map(lambda c: not c == ord("."), row))
    for row in Path(sys.argv[1]).read_bytes().splitlines()
]
ny = len(data)
nx = len(data[0])

count = 0
for y, row in enumerate(data):
    # find starting corner
    for x, value in enumerate(row):
        if not value:
            continue
        # find next corner (clockwise)
        for dy in range(0, ny - y):
            for dx in range(1, nx - x):
                if not data[y + dy][x + dx]:
                    continue

                # check rotated square
                try:
                    if (
                        x - dy >= 0
                        and data[y + dx][x - dy]
                        and data[y + dx + dy][x - dy + dx]
                    ):
                        count += 1
                except IndexError:
                    continue

print(count)
