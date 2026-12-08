from string import Template

from aoc.config import YEAR

TEMPLATE = Template('''\
"""Advent of Code $year, Day $day: https://adventofcode.com/$year/day/$day"""

from aoc import Example, run
from aoc.utils import *  # ints, lines, grid, DIRS4, Counter, deque, cache, ...

# Examples from the puzzle text; fill in the expected answers.
# A part only runs on an example once its answer is set (or while none are set).
EXAMPLES = [
    Example(
        r"""
$example
""",
        part1=None,
        part2=None,
    ),
]

# Your accepted answers; once filled in, `aoc` and pytest flag regressions.
ANSWERS = {1: None, 2: None}


def parse(data: str):
    return data.splitlines()


def part1(data: str):
    rows = parse(data)
    return None


def part2(data: str):
    rows = parse(data)
    return None


if __name__ == "__main__":
    run(__file__)
''')


def render(day: int, example: str = "") -> str:
    return TEMPLATE.substitute(year=YEAR, day=day, example=example)
