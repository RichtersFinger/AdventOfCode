"""Advent of Code 2026 - Day 5: Rhythmic Factory, Part 1"""

import sys
from pathlib import Path
import re
from functools import partial
from itertools import product


class Operations:
    RE_DIGIT = re.compile(r"\[([0-9]+)\]")
    RE_MULT = re.compile(r"\[\*([0-9]+)\]")
    RE_DIV = re.compile(r"\[/([0-9]+)\]")
    RE_REPL = re.compile(r"\[([0-9]+)->([0-9]+)\]")
    RE_OCT = re.compile(r"\[oct\]")
    RE_BKSP = re.compile(r"\[bksp\]")

    @staticmethod
    def digit(display: str, digit: str) -> str:
        if display == "0":
            return digit
        return display + digit

    @staticmethod
    def mult(display: str, factor: int) -> str:
        return str(int(display) * factor)

    @staticmethod
    def div(display: str, divisor: int) -> str:
        return str(int(display) // divisor)

    @staticmethod
    def repl(display: str, from_: str, to: str) -> str:
        return display.replace(from_, to)

    @staticmethod
    def oct_(display: str) -> str:
        return oct(int(display))[2:]

    @staticmethod
    def bksp(display: str) -> str:
        if len(display) == 1:
            return "0"
        return display[:-1]

    @classmethod
    def from_string(cls, button: str):
        """Returns callback running a button press."""
        if m := cls.RE_DIGIT.match(button):
            return partial(cls.digit, digit=m.groups()[0])
        if m := cls.RE_MULT.match(button):
            return partial(cls.mult, factor=int(m.groups()[0]))
        if m := cls.RE_DIV.match(button):
            return partial(cls.div, divisor=int(m.groups()[0]))
        if m := cls.RE_REPL.match(button):
            return partial(cls.repl, from_=m.groups()[0], to=m.groups()[1])
        if cls.RE_OCT.match(button):
            return cls.oct_
        if cls.RE_BKSP.match(button):
            return cls.bksp
        # no-op
        return lambda d: d


buttons = list(
    map(
        Operations.from_string,
        Path(sys.argv[1]).read_text(encoding="utf-8").strip().split(),
    )
)


if __name__ == "__main__":
    known = set()
    for seq in product(buttons + [Operations.from_string("")], repeat=3):
        display = "0"
        for op in seq:
            display = op(display)
        known.add(display)

    print(sum(map(int, known)))
