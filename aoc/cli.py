"""aoc new N | aoc fetch N | aoc run [N] [--example FILE]"""

import argparse
import importlib
import sys
import time
from pathlib import Path

from aoc import DAYS, DAYS_DIR, ROOT, day_dir
from aoc.fetch import fetch_input

TEMPLATE_DIR = ROOT / "templates" / "day"


def day_arg(value: str) -> int:
    day = int(value)
    if not 1 <= day <= DAYS:
        raise argparse.ArgumentTypeError(f"day must be in 1..{DAYS}")
    return day


def cmd_new(day: int, no_fetch: bool) -> None:
    target = day_dir(day)
    (DAYS_DIR / "__init__.py").touch()
    if target.exists():
        print(f"{target.relative_to(ROOT)} already exists, leaving files untouched")
    else:
        target.mkdir(parents=True)
        (target / "__init__.py").touch()
        for template in TEMPLATE_DIR.glob("*.py"):
            text = template.read_text().replace("{day}", str(day))
            (target / template.name).write_text(text)
        print(f"created {target.relative_to(ROOT)}")
    if not no_fetch:
        fetch_input(day)


def run_day(day: int, input_path: Path | None = None) -> None:
    module = importlib.import_module(f"days.day{day:02d}.solution")
    path = input_path or day_dir(day) / "input.txt"
    if not path.exists():
        print(f"day {day:02d}: no input ({path.relative_to(ROOT)}), run `aoc fetch {day}`")
        return
    raw = path.read_text()

    for part in ("part1", "part2"):
        start = time.perf_counter()
        answer = getattr(module, part)(module.parse(raw))
        elapsed = (time.perf_counter() - start) * 1000
        print(f"day {day:02d} {part}: {answer!s:<20} {elapsed:9.1f} ms")


def cmd_run(day: int | None, example: Path | None) -> None:
    if day is not None:
        run_day(day, example)
        return
    for d in range(1, DAYS + 1):
        if (day_dir(d) / "solution.py").exists():
            run_day(d)


def main() -> None:
    # Make `days` importable regardless of the current directory.
    sys.path.insert(0, str(ROOT))

    parser = argparse.ArgumentParser(prog="aoc")
    sub = parser.add_subparsers(dest="command", required=True)

    p_new = sub.add_parser("new", help="create days/dayNN from the template and fetch input")
    p_new.add_argument("day", type=day_arg)
    p_new.add_argument("--no-fetch", action="store_true")

    p_fetch = sub.add_parser("fetch", help="download input for a day (cached)")
    p_fetch.add_argument("day", type=day_arg)
    p_fetch.add_argument("--force", action="store_true", help="re-download even if cached")

    p_run = sub.add_parser("run", help="run one day, or all existing days")
    p_run.add_argument("day", type=day_arg, nargs="?")
    p_run.add_argument("--example", type=Path, help="run on another input file")

    args = parser.parse_args()
    match args.command:
        case "new":
            cmd_new(args.day, args.no_fetch)
        case "fetch":
            fetch_input(args.day, args.force)
        case "run":
            cmd_run(args.day, args.example)


if __name__ == "__main__":
    main()
