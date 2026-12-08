"""Every example with an expected answer, and every recorded ANSWERS entry, as a test.

    uv run pytest                 # everything
    uv run pytest -k day03        # one day
    uv run pytest -k "day03 and ex"   # just day 3's examples

Also shows up in VS Code's Testing panel, where you can run/debug each one.
"""

import pytest

from aoc import core
from aoc.config import input_path


def _example_cases():
    for day in core.discover_days():
        for i, ex in enumerate(core.examples(core.load_day(day)), 1):
            for part in (1, 2):
                if ex.expected(part) is not None:
                    yield pytest.param(day, i, part, id=f"day{day:02d}-ex{i}-part{part}")


def _answer_cases():
    for day in core.discover_days():
        for part in core.answers(core.load_day(day)):
            yield pytest.param(
                day, part, id=f"day{day:02d}-input-part{part}",
                marks=pytest.mark.skipif(not input_path(day).exists(), reason="no input file"),
            )


@pytest.mark.parametrize(("day", "idx", "part"), list(_example_cases()))
def test_example(day, idx, part):
    mod = core.load_day(day)
    ex = core.examples(mod)[idx - 1]
    result, _ = core.call_part(mod, part, ex.data, ex.kwargs)
    assert str(result) == str(ex.expected(part))


@pytest.mark.parametrize(("day", "part"), list(_answer_cases()))
def test_answer(day, part):
    mod = core.load_day(day)
    result, _ = core.call_part(mod, part, input_path(day).read_text())
    assert str(result) == str(core.answers(mod)[part])
