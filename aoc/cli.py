"""The `aoc` command. Run `uv run aoc --help`."""

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

from aoc import core, web
from aoc.config import YEAR, day_path, input_path, rel
from aoc.template import render

# ---------------------------------------------------------------- output helpers

_COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def _c(code: str, s: str) -> str:
    return f"\033[{code}m{s}\033[0m" if _COLOR else s


def bold(s: str) -> str:
    return _c("1", s)


def dim(s: str) -> str:
    return _c("2", s)


def green(s: str) -> str:
    return _c("32", s)


def red(s: str) -> str:
    return _c("31", s)


def yellow(s: str) -> str:
    return _c("33", s)


def fmt_secs(secs: float) -> str:
    if secs < 1e-3:
        return f"{secs * 1e6:.0f}µs"
    if secs < 1:
        return f"{secs * 1e3:.1f}ms"
    return f"{secs:.2f}s"


def report(label: str, result: Any, secs: float, expected: Any = None) -> bool:
    """Print one result line. Returns False if it didn't match `expected`."""
    if result is None and expected is None:
        print(f"  {label}  {dim('— (returned None)')}")
        return True
    text = str(result)
    if expected is None:
        mark, ok = "", True
    elif core.matches(result, expected):
        mark, ok = green("✓"), True
    else:
        mark, ok = red(f"✗ expected {expected}"), False
    if "\n" in text:  # e.g. answers drawn as ASCII art
        print(f"  {label}  {mark}  {dim(fmt_secs(secs))}")
        print("\n".join("    " + line for line in text.splitlines()))
    else:
        print(f"  {label}  {bold(text.ljust(16))}  {mark}  {dim(fmt_secs(secs))}".rstrip())
    return ok


# ---------------------------------------------------------------- day helpers


def parse_day(value: str) -> int:
    m = re.fullmatch(r"(?:day)?0*(\d+)", Path(value).stem)
    if not m or not 1 <= int(m.group(1)) <= 25:
        raise argparse.ArgumentTypeError(
            f"can't tell which day {value!r} is (use e.g. 3, 03, day03 or days/day03.py)"
        )
    return int(m.group(1))


def today() -> int:
    now = dt.datetime.now(web.EASTERN)
    if now.year == YEAR and now.month == 12 and now.day <= 25:
        return now.day
    raise SystemExit(f"It isn't December {YEAR} (US Eastern) — pass a day number.")


def load_day_or_exit(day: int) -> ModuleType:
    path = day_path(day)
    if not path.exists():
        raise SystemExit(f"{rel(path)} doesn't exist yet. Create it with:  uv run aoc new {day}")
    return core.load_day(day)


def get_input(day: int) -> str | None:
    """Cached input text, downloading it first if needed. None (with a message) on failure."""
    path = input_path(day)
    if path.exists():
        return path.read_text()
    token = web.session_token()
    if not token:
        print(
            red(f"No input at {rel(path)} and no session cookie to download it.\n")
            + "  Paste your input into that file, or put your adventofcode.com `session`\n"
            + "  cookie in .aoc-session (or $AOC_SESSION) to download automatically."
        )
        return None
    print(dim(f"downloading input for day {day}…"))
    try:
        text = web.fetch_input(day, token)
    except web.FetchError as e:
        print(red(f"couldn't download input: {e}"))
        return None
    path.parent.mkdir(exist_ok=True)
    path.write_text(text)
    print(dim(f"saved {rel(path)}"))
    return text


# ---------------------------------------------------------------- commands

EPILOG = f"""\
other commands:
  aoc new [DAY]     create days/dayNN.py from the template, download input + first example
  aoc fetch [DAY]   just download the input to inputs/dayNN.txt
  aoc all           run every day on its real input
  uv run pytest     check every example (and recorded ANSWERS) as tests

examples:
  aoc               today's puzzle (Dec {YEAR}): examples, then real input
  aoc 3 -e          day 3, examples only
  aoc 3 -p 2 -i     day 3, part 2, real input only
  aoc 3 -f my.txt   day 3 on another input file ('-' = stdin)
  python days/day03.py -e    same flags work when running a day file directly
"""


def run_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="aoc",
        description=f"Run an Advent of Code {YEAR} solution against its examples and input.",
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument(
        "day", nargs="?", type=parse_day,
        help="3, 03, day03 or days/day03.py (default: today)",
    )
    p.add_argument("-p", "--part", type=int, choices=(1, 2), help="only run this part")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("-e", "--examples", action="store_true", help="only run the examples")
    mode.add_argument(
        "-i", "--input", dest="input_only", action="store_true",
        help="only run the real input (skip examples)",
    )
    mode.add_argument(
        "-f", "--file", type=Path,
        help="run on this input file instead of inputs/dayNN.txt ('-' = stdin); skips examples",
    )
    p.add_argument("-c", "--copy", action="store_true", help="copy the last answer to the clipboard")
    return p


def run_examples(day: int, mod: ModuleType, parts: list[int]) -> bool:
    exs = core.examples(mod)
    if not exs:
        print(dim(f"Day {day:02d} · no examples"))
        return True
    print(bold(f"Day {day:02d} · examples"))
    ok = True
    for i, ex in enumerate(exs, 1):
        for part in ex.parts_to_run(parts):
            result, secs = core.call_part(mod, part, ex.data, ex.kwargs)
            ok &= report(f"ex {i} part {part}", result, secs, ex.expected(part))
    return ok


def cmd_run(argv: list[str], module: ModuleType | None = None) -> int:
    args = run_parser().parse_args(argv)
    day = args.day or today()
    mod = module or load_day_or_exit(day)
    parts = [args.part] if args.part else [1, 2]

    if not (args.input_only or args.file):
        if not run_examples(day, mod, parts):
            print(yellow("examples failed — skipping real input (use -i to run it anyway)"))
            return 1
        if args.examples:
            return 0

    if args.file:
        data = sys.stdin.read() if str(args.file) == "-" else args.file.read_text()
        label, known = ("stdin" if str(args.file) == "-" else rel(args.file)), {}
    else:
        data = get_input(day)
        if data is None:
            return 1
        label, known = rel(input_path(day)), core.answers(mod)

    print(bold(f"Day {day:02d} · {label}"))
    ok, last = True, None
    for part in parts:
        result, secs = core.call_part(mod, part, data)
        ok &= report(f"part {part}", result, secs, known.get(part))
        if result is not None:
            last = result

    if args.copy and last is not None:
        try:
            subprocess.run(["pbcopy"], input=str(last).encode(), check=True)
            print(dim(f"copied {last} to clipboard"))
        except (OSError, subprocess.CalledProcessError):
            print(yellow("couldn't copy (pbcopy not available)"))
    return 0 if ok else 1


def cmd_new(argv: list[str], fetch_only: bool = False) -> int:
    p = argparse.ArgumentParser(prog="aoc fetch" if fetch_only else "aoc new")
    p.add_argument("day", nargs="?", type=parse_day, help="default: today")
    day = p.parse_args(argv).day or today()

    if not fetch_only:
        path = day_path(day)
        if path.exists():
            print(dim(f"{rel(path)} already exists — leaving it alone"))
        else:
            example = ""
            if token := web.session_token():
                try:
                    example = web.fetch_example(day, token) or ""
                except web.FetchError as e:
                    print(yellow(f"couldn't fetch example: {e}"))
            path.write_text(render(day, example))
            note = " with the puzzle's first code block as the example" if example else ""
            print(green(f"created {rel(path)}") + note)

    ok = get_input(day) is not None
    if not fetch_only:
        print(f"\nnext: uv run aoc {day} -e   (or open {rel(day_path(day))} and press ⇧⌘B)")
    return 0 if ok else 1


def cmd_all(argv: list[str]) -> int:
    argparse.ArgumentParser(prog="aoc all", description="Run every day on its real input.").parse_args(argv)
    ok, total = True, 0.0
    for day in core.discover_days():
        mod = core.load_day(day)
        path = input_path(day)
        if not path.exists():
            print(dim(f"Day {day:02d} · no input ({rel(path)})"))
            continue
        data, known = path.read_text(), core.answers(mod)
        print(bold(f"Day {day:02d}"))
        for part in (1, 2):
            result, secs = core.call_part(mod, part, data)
            total += secs
            ok &= report(f"part {part}", result, secs, known.get(part))
    print(dim(f"total {fmt_secs(total)}"))
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    match argv[:1]:
        case ["new"]:
            return cmd_new(argv[1:])
        case ["fetch"]:
            return cmd_new(argv[1:], fetch_only=True)
        case ["all"]:
            return cmd_all(argv[1:])
        case _:
            return cmd_run(argv)


def run(file: str) -> None:
    """For `if __name__ == "__main__": run(__file__)` in day files, so
    `python days/day03.py [flags]` (and VS Code's Run Python File button) works."""
    raise SystemExit(cmd_run([file, *sys.argv[1:]], module=sys.modules["__main__"]))
