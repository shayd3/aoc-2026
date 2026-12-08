from pathlib import Path

YEAR = 2026

ROOT = Path(__file__).resolve().parent.parent
DAYS_DIR = ROOT / "days"
INPUTS_DIR = ROOT / "inputs"


def day_path(day: int) -> Path:
    return DAYS_DIR / f"day{day:02d}.py"


def input_path(day: int) -> Path:
    return INPUTS_DIR / f"day{day:02d}.txt"


def rel(path: Path) -> str:
    """Path relative to the repo root, for printing."""
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)
