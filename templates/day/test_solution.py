from .solution import parse, part1, part2

EXAMPLE = """\
"""


def test_part1() -> None:
    assert part1(parse(EXAMPLE)) == 0


def test_part2() -> None:
    assert part2(parse(EXAMPLE)) == 0
