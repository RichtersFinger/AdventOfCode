"""Advent of Code 2026 - Day 1: Dusty Shed"""

import sys
from pathlib import Path
from collections import Counter
from math import prod

bins = tuple(
    map(
        lambda x: int(x[0]),
        Counter(
            Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
        ).most_common(),
    )
)
print(
    prod(bins[:3]),
    prod(bins[-3:]),
)
