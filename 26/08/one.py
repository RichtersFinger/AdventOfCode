"""Advent of Code 2026 - Day 8: Word Pass, Part 1"""

import sys
from itertools import count


with open(sys.argv[1], "r", encoding="utf-8") as file:
    seed = file.readline().split()[1]
    start = int(file.readline().split()[2]) - 1
    length = int(file.readline().split()[2])


word = seed
for i in count(0):
    if len(word) >= start + length:
        break
    word += word[i : 2 * i + 1][::-1]


print(word[start : start + length])
