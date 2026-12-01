from .solution import parse, part1, part2

EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_part1() -> None:
    assert part1(parse(EXAMPLE)) == 186276


def test_part2() -> None:
    assert part2(parse(EXAMPLE)) == 193050
