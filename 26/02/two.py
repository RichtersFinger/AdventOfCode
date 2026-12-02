"""Advent of Code 2026 - Day 2: Fulminating Farmland, Part 2"""

import sys
from pathlib import Path

waypoints = {waypoint: position for position, waypoint in enumerate(b"roygbv")}
n = len(waypoints)

program = sorted(
    Path(sys.argv[1]).read_bytes(), key=lambda x: (n - waypoints[x]) % n
)

position = 0
distance = 0
for instruction in program:
    distance += (waypoints[instruction] - position + n) % n or n
    position = waypoints[instruction]

print(distance)
