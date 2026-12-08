"""Advent of Code 2026, Day 2: https://adventofcode.com/2026/day/2"""

from aoc import Example, run
from aoc.utils import *  # ints, lines, grid, DIRS4, Counter, deque, cache, ...

# Examples from the puzzle text; fill in the expected answers.
# A part only runs on an example once its answer is set (or while none are set).
EXAMPLES = [
    Example(
        r"""roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv""",part1=16,part2=None),
    Example(r"""roygbv""", part1=11, part2=None),
    Example(r"""vbgyor""", part1=30, part2=None),
    Example(r"""vvvvvv""", part1=35, part2=None)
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
