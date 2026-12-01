"""Download puzzle input once and cache it in days/dayNN/input.txt."""

import os
import urllib.error
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

from aoc import ROOT, YEAR, day_dir

REPO_URL = "https://github.com/EvilPug/advent-of-code-2026"


def load_env(path: Path = ROOT / ".env") -> None:
    """Minimal .env loader, so the project has no runtime dependencies."""
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


def unlock_time(day: int) -> datetime:
    # Puzzles unlock at midnight US Eastern (UTC-5 in December).
    return datetime(YEAR, 12, day, 5, 0, tzinfo=UTC)


def fetch_input(day: int, force: bool = False) -> Path:
    target = day_dir(day) / "input.txt"
    if target.exists() and not force:
        print(f"day {day:02d}: input already cached ({target.relative_to(ROOT)})")
        return target

    if datetime.now(UTC) < unlock_time(day):
        opens = f"{unlock_time(day):%Y-%m-%d %H:%M} UTC"
        raise SystemExit(f"day {day:02d} is not unlocked yet (opens {opens})")

    load_env()
    session = os.environ.get("AOC_SESSION")
    if not session:
        raise SystemExit("AOC_SESSION is not set: copy .env.example to .env and fill it in")
    contact = os.environ.get("AOC_CONTACT", "")

    request = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={
            "Cookie": f"session={session}",
            "User-Agent": f"{REPO_URL} by {contact}".strip(),
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = response.read().decode()
    except urllib.error.HTTPError as e:
        hint = " (session cookie expired?)" if e.code in (400, 401, 500) else ""
        raise SystemExit(f"failed to fetch day {day}: HTTP {e.code}{hint}") from e

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(data)
    print(f"day {day:02d}: input saved to {target.relative_to(ROOT)}")
    return target
