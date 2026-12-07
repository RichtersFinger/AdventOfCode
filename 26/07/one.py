"""Advent of Code 2026 - Day 7: Lava Flows, Part 1"""

import sys
from pathlib import Path
import re
from dataclasses import dataclass


@dataclass
class RelHint:
    name: str
    other: str
    delta: tuple[int, int]

    PATTERN = re.compile(r"(.+) is (.+),(.+) from (.+)")

    @classmethod
    def from_match(cls, m: re.Match):
        return cls(
            m.groups()[0],
            m.groups()[3],
            (int(m.groups()[1]), int(m.groups()[2])),
        )


@dataclass
class AbsHint:
    name: str
    location: tuple[int, int]

    PATTERN = re.compile(r"(.+) is at (.+),(.+)")

    @classmethod
    def from_match(cls, m: re.Match):
        return cls(
            m.groups()[0],
            (int(m.groups()[1]), int(m.groups()[2])),
        )


@dataclass
class BetweenHint:
    name: str
    other: str
    other2: str

    PATTERN = re.compile(r"(.+) is between (.+) and (.+)")

    @classmethod
    def from_match(cls, m: re.Match):
        return cls(*m.groups())


def parse_hint(hint: str) -> RelHint | AbsHint | BetweenHint:
    for hint_class in (RelHint, AbsHint, BetweenHint):
        match = hint_class.PATTERN.fullmatch(hint)
        if match is None:
            continue
        return hint_class.from_match(match)
    raise RuntimeError("No matching hint pattern for: " + hint)


def find_item(
    target: str, hints: dict[str, RelHint | AbsHint | BetweenHint]
) -> tuple[int, int]:
    if isinstance(hints[target], RelHint):
        hints[hints[target].other] = AbsHint(
            hints[target].other, find_item(hints[target].other, hints)
        )
        hints[target] = AbsHint(
            target,
            (
                hints[hints[target].other].location[0]
                + hints[target].delta[0],
                hints[hints[target].other].location[1]
                + hints[target].delta[1],
            ),
        )
    if isinstance(hints[target], BetweenHint):
        hints[hints[target].other] = AbsHint(
            hints[target].other, find_item(hints[target].other, hints)
        )
        hints[hints[target].other2] = AbsHint(
            hints[target].other2, find_item(hints[target].other2, hints)
        )
        hints[target] = AbsHint(
            target,
            (
                (hints[hints[target].other].location[0]
                + hints[hints[target].other2].location[0])//2,
                (hints[hints[target].other].location[1]
                + hints[hints[target].other2].location[1])//2,
            ),
        )

    if not isinstance(hints[target], AbsHint):
        raise RuntimeError(f"Could not resolve target '{target}'.")

    return hints[target].location


hints = {
    h.name: h
    for h in map(
        parse_hint,
        Path(sys.argv[1]).read_text(encoding="utf-8").splitlines(),
    )
}

if __name__ == "__main__":
    print(find_item("SHOVEL", hints))
