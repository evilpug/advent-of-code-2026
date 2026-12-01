from pathlib import Path

YEAR = 2026
DAYS = 12
ROOT = Path(__file__).resolve().parent.parent
DAYS_DIR = ROOT / "days"


def day_dir(day: int) -> Path:
    return DAYS_DIR / f"day{day:02d}"
