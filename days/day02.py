"""Advent of Code 2026, Day 2: https://adventofcode.com/2026/day/2"""

from aoc import Example, run
from aoc.utils import *  # ints, lines, grid, DIRS4, Counter, deque, cache, ...

# Examples from the puzzle text; fill in the expected answers.
# A part only runs on an example once its answer is set (or while none are set).
EXAMPLES = [
    Example(r"""obbvb""",part1=16,part2=None),
    Example(r"""roygbv""", part1=11, part2=None),
    Example(r"""vbgyor""", part1=30, part2=None),
    Example(r"""vvvvvv""", part1=35, part2=None)
]

# Your accepted answers; once filled in, `aoc` and pytest flag regressions.
ANSWERS = {1: 3880, 2: None}


def parse(data: str):

    return data.strip()


def part1(data: str):
    program = parse(data)
    waypoints = "roygbv"

    current_position = 0
    total_distance = 0
    for color in program:
        distance = (waypoints.index(color) - current_position) % len(waypoints)
        # accounts for double color (i.e. o<bb>vb or vvvvvv)
        if distance == 0:
            distance = len(waypoints)
        total_distance += distance
        current_position = waypoints.index(color)
    return total_distance


def part2(data: str):
    rows = parse(data)
    return None


if __name__ == "__main__":
    run(__file__)
