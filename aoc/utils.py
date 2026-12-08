"""Helpers for day files: `from aoc.utils import *`.

Also re-exports the stdlib bits AoC solutions reach for constantly.
"""

from __future__ import annotations

import heapq
import itertools
import math
import re
from collections import Counter, defaultdict, deque
from collections.abc import Iterable, Iterator
from functools import cache, reduce
from itertools import combinations, count, pairwise, permutations, product

__all__ = [
    # stdlib
    "heapq", "itertools", "math", "re",
    "Counter", "defaultdict", "deque", "cache", "reduce",
    "combinations", "count", "pairwise", "permutations", "product",
    # parsing
    "ints", "uints", "lines", "paragraphs", "grid", "grid_list",
    # grids
    "Point", "DIRS4", "DIRS8", "add", "neighbors", "in_bounds", "show",
]

# ---------------------------------------------------------------- parsing


def ints(s: str) -> list[int]:
    """All integers in s, including negatives: 'x=-3, y=12' -> [-3, 12]."""
    return [int(x) for x in re.findall(r"-?\d+", s)]


def uints(s: str) -> list[int]:
    """All non-negative integers (treats '-' as a separator): '1-5' -> [1, 5]."""
    return [int(x) for x in re.findall(r"\d+", s)]


def lines(s: str) -> list[str]:
    return s.splitlines()


def paragraphs(s: str) -> list[str]:
    """Blocks separated by blank lines."""
    return s.strip("\n").split("\n\n")


Point = tuple[int, int]  # (row, col)


def grid(s: str) -> dict[Point, str]:
    """{(row, col): char}. Out-of-bounds lookups: g.get(p)."""
    return {(r, c): ch for r, line in enumerate(s.splitlines()) for c, ch in enumerate(line)}


def grid_list(s: str) -> list[list[str]]:
    return [list(line) for line in s.splitlines()]


# ---------------------------------------------------------------- grids

DIRS4: list[Point] = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # up, right, down, left (clockwise)
DIRS8: list[Point] = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]


def add(a: Point, b: Point) -> Point:
    return a[0] + b[0], a[1] + b[1]


def neighbors(p: Point, dirs: Iterable[Point] = DIRS4) -> Iterator[Point]:
    r, c = p
    for dr, dc in dirs:
        yield r + dr, c + dc


def in_bounds(p: Point, rows: int, cols: int) -> bool:
    return 0 <= p[0] < rows and 0 <= p[1] < cols


def show(g: dict[Point, str] | Iterable[Point], fill: str = ".") -> str:
    """Render a grid dict, or a set of points as '#', for debugging."""
    if not isinstance(g, dict):
        g = {p: "#" for p in g}
    if not g:
        return ""
    rs = [r for r, _ in g]
    cs = [c for _, c in g]
    return "\n".join(
        "".join(g.get((r, c), fill) for c in range(min(cs), max(cs) + 1))
        for r in range(min(rs), max(rs) + 1)
    )
