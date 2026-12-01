import re

_INT = re.compile(r"-?\d+")


def ints(text: str) -> list[int]:
    """All integers in a string, including negative ones: 'x=-3, y=12' -> [-3, 12]."""
    return [int(x) for x in _INT.findall(text)]


def lines(raw: str) -> list[str]:
    return raw.strip("\n").splitlines()


def blocks(raw: str) -> list[str]:
    """Blank-line separated sections."""
    return raw.strip("\n").split("\n\n")
