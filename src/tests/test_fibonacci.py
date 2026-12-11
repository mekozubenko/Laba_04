import pytest

from algorithms.fibonacci import fibonacci_iterative, fibonacci_recursive


@pytest.mark.parametrize("func", [fibonacci_iterative, fibonacci_recursive])
@pytest.mark.parametrize("n, expected", [
    (0, 0),
    (1, 1),
    (2, 1),
    (5, 5),
    (10, 55),
    (20, 6765),
])
def test_fibonacci_valid(func, n, expected):
    assert func(n) == expected


@pytest.mark.parametrize("func", [fibonacci_iterative, fibonacci_recursive])
@pytest.mark.parametrize("n", [-1, -10, -100])
def test_fibonacci_negative(func, n):
    with pytest.raises(ValueError):
        func(n)


@pytest.mark.parametrize("func", [fibonacci_iterative, fibonacci_recursive])
@pytest.mark.parametrize("n", [
    2.5,
    "5",
    True,
    False,
    None,
    [1, 2],
])
def test_fibonacci_invalid_type(func, n):
    with pytest.raises(TypeError):
        func(n)