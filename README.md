# Advent of Code 2026

Python 3.14 + `uv`. Solutions live in `days/dayNN.py`; inputs are cached in `inputs/` (gitignored).

## Setup (once)

```bash
uv sync
```

Optional, for auto-downloading inputs: copy the `session` cookie from adventofcode.com
(browser devtools → Application → Cookies) into `.aoc-session` (gitignored), or export `AOC_SESSION`.
Without it, paste your input into `inputs/dayNN.txt` yourself.

## Daily loop

```bash
uv run aoc new          # scaffold today's day file + download input + first example
uv run aoc              # run today: examples first, then real input if they pass
uv run aoc 3 -e         # day 3, examples only
uv run aoc 3 -p 2 -i    # day 3, part 2, real input only
uv run aoc 3 -f x.txt   # day 3 on another file ('-' = stdin)
uv run aoc 3 -c         # ...and copy the answer to the clipboard
uv run aoc all          # every day, real input, with timings
uv run pytest           # all examples + recorded answers as tests (-k day03 for one day)
```

A day file has `EXAMPLES` (input + expected answers per part), `ANSWERS` (your accepted answers,
for regression checks), and `part1(data)` / `part2(data)` that take the raw input string.
If an example needs different parameters than the real input, use
`Example(..., kwargs={"size": 7})` with `def part1(data, size=71)`.

## VS Code

Open the folder (`code .`), install the recommended extensions, and with a day file open:

- **⇧⌘B** — run the current day (examples, then input)
- **F5** — debug the current day; pick "examples only" / "real input only" / "ask for flags" in Run and Debug
- **▶ Run Python File** — works too (`python days/dayNN.py` accepts the same flags)
- **Testing panel** — one test per example/answer, each runnable/debuggable
- **Shift+Enter** — send a selection or `# %%` cell to the Interactive Window to poke at data
