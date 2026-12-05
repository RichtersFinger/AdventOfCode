"""Advent of Code 2026 - Day 5: Rhythmic Factory, Part 2"""

import one


if __name__ == "__main__":
    known = set()
    remaining = set("0")
    while remaining:
        known.add(display := remaining.pop())
        remaining.update(
            set(
                display if len(ndisplay := op(display)) > 4 else ndisplay
                for op in one.buttons
            ).difference(known)
        )

    print(sum(map(int, known)))
