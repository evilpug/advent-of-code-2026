"""Day {day}: https://adventofcode.com/2026/day/{day}"""

from pathlib import Path

from aoc.utils.parse import lines

type Data = list[str]


def parse(raw: str) -> Data:
    return lines(raw)


def part1(data: Data) -> int:
    return 0


def part2(data: Data) -> int:
    return 0


if __name__ == "__main__":
    input_data = (Path(__file__).parent / "input.txt").read_text()
    print(part1(parse(input_data)))
    print(part2(parse(input_data)))
