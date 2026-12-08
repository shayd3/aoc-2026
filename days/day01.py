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
        part1=186276,
        part2=193050,
    ),
]

# Your accepted answers; once filled in, `aoc` and pytest flag regressions.
ANSWERS = {1: 164978112, 2: None}


def parse(data: str):
    return data.splitlines()


def part1(data: str):
    rows = ints(data)
    id_count = Counter(rows)
    return math.prod(key for key, _ in id_count.most_common(3))


def part2(data: str):
    rows = ints(data)
    id_count = Counter(rows)
    return math.prod(key for key, _ in id_count.most_common()[:-4:-1])


if __name__ == "__main__":
    run(__file__)
