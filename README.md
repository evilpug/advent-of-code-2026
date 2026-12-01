# Advent of Code 2026

Solutions for [Advent of Code 2026](https://adventofcode.com/2026) in Python.

## Setup

```bash
uv sync
cp .env.example .env
```

## Usage

```bash
uv run aoc new 3          # create days/day03 from the template and fetch the input
uv run aoc fetch 3        # (re)fetch input only; cached, use --force to re-download
uv run aoc run 3          # run day 3 with timings
uv run aoc run            # run all solved days
uv run pytest days/day03  # run the example tests for day 3
uv run ruff check .
```

Puzzle inputs are not committed, as the AoC author asks.
