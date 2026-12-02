"""Advent of Code 2026 - Day 2: Fulminating Farmland, Part 1"""

import sys
from pathlib import Path

waypoints = {waypoint: position for position, waypoint in enumerate(b"roygbv")}
n = len(waypoints)

program = Path(sys.argv[1]).read_bytes()
print(
    sum(
        map(
            lambda x: (waypoints[x[1]] - waypoints[x[0]] + n) % n or n,
            zip(b"r" + program, program),
        )
    )
)
