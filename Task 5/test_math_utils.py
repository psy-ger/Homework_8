import pytest
from math_utils import divide


@pytest.mark.parametrize("a,b,expected", [
    (10, 2, 5.0),
    (9, 3, 3.0),
    (-6, 2, -3.0),
    (0, 1, 0.0),
])
def test_divide_parametrized(a, b, expected):
    assert divide(a, b) == expected


def test_divide_zero_division():
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)
