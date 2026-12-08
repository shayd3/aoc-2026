"""Advent of Code 2026, Day 1: https://adventofcode.com/2026/day/1"""

from aoc import Example, run
from aoc.utils import *  # ints, lines, grid, DIRS4, Counter, deque, cache, ...

# Examples from the puzzle text; fill in the expected answers.
# A part only runs on an example once its answer is set (or while none are set).
EXAMPLES = [
    Example(
        r"""
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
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
    print(rows)
    return None


def part2(data: str):
    rows = parse(data)
    print(rows)
    return None


if __name__ == "__main__":
    run(__file__)
