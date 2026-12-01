"""Day 1: https://adventofcode.com/2026/day/1"""

import math
from collections import Counter
from pathlib import Path

from aoc.utils.parse import lines


def parse(raw: str) -> list[int]:
    return [int(x) for x in lines(raw)]


def part1(data: list[int]) -> int:
    counter = Counter(data)
    top_3 = [x[0] for x in counter.most_common(3)]
    return math.prod(top_3)


def part2(data: list[int]) -> int:
    counter = Counter(data)
    bottom_3 = sorted(counter, key=lambda x: counter[x])[:3]
    return math.prod(bottom_3)


if __name__ == "__main__":
    input_data = (Path(__file__).parent / "input.txt").read_text()
    print(part1(parse(input_data)))
    print(part2(parse(input_data)))
