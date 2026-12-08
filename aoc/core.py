"""Loading day modules and calling their part functions."""

from __future__ import annotations

import importlib
import re
import time
from dataclasses import dataclass, field
from types import ModuleType
from typing import Any

from aoc.config import DAYS_DIR


@dataclass
class Example:
    """An example input from the puzzle text and its expected answers.

    `kwargs` are passed to part1/part2 when running this example, for puzzles
    where the example uses different parameters than the real input
    (e.g. `Example(..., kwargs={"size": 7})` with `def part1(data, size=71)`).
    """

    data: str
    part1: Any = None
    part2: Any = None
    kwargs: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        # Let examples be written as r"""\n...\n""" and look like real input files
        # (one trailing newline). Leading spaces are kept: they can be significant.
        self.data = self.data.removeprefix("\n").rstrip("\n") + "\n"

    def expected(self, part: int) -> Any:
        return self.part1 if part == 1 else self.part2

    def parts_to_run(self, parts: list[int]) -> list[int]:
        """Parts with an expected answer; all parts while none are filled in yet."""
        if self.part1 is None and self.part2 is None:
            return parts
        return [p for p in parts if self.expected(p) is not None]


def discover_days() -> list[int]:
    return sorted(
        int(m.group(1))
        for p in DAYS_DIR.glob("day*.py")
        if (m := re.fullmatch(r"day(\d+)", p.stem))
    )


def load_day(day: int) -> ModuleType:
    return importlib.import_module(f"days.day{day:02d}")


def examples(mod: ModuleType) -> list[Example]:
    return [ex for ex in getattr(mod, "EXAMPLES", []) if ex.data.strip()]


def answers(mod: ModuleType) -> dict[int, Any]:
    return {p: a for p, a in (getattr(mod, "ANSWERS", None) or {}).items() if a is not None}


def call_part(mod: ModuleType, part: int, data: str, kwargs: dict[str, Any] | None = None) -> tuple[Any, float]:
    """Run partN on data. Returns (result, seconds). Missing function -> None."""
    fn = getattr(mod, f"part{part}", None)
    if fn is None:
        return None, 0.0
    start = time.perf_counter()
    result = fn(data, **(kwargs or {}))
    return result, time.perf_counter() - start


def matches(result: Any, expected: Any) -> bool:
    # AoC answers are submitted as text, so 42 == "42".
    return result is not None and str(result) == str(expected)
