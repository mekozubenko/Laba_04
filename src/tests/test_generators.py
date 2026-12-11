import pytest

from algorithms.generators import (
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
)


generators = [
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
]


@pytest.mark.parametrize("func", generators)
@pytest.mark.parametrize("n", [0, 1, 10, 100])
def test_length(func, n):
    result = func(n, seed=42)

    assert isinstance(result, list)
    assert len(result) == n


@pytest.mark.parametrize("func", generators)
def test_empty_list(func):
    assert func(0) == []


@pytest.mark.parametrize("func", generators)
def test_reproducibility(func):
    result1 = func(100, seed=42)
    result2 = func(100, seed=42)

    assert result1 == result2


def test_generate_random():
    result = generate_random(100, seed=42)

    assert all(0 <= x < 100 for x in result)
    assert len(set(result)) > 1


def test_generate_sorted():
    result = generate_sorted(100, seed=42)
    original = generate_random(100, seed=42)

    assert result == sorted(original)


def test_generate_reversed():
    result = generate_reversed(100, seed=42)
    original = generate_random(100, seed=42)

    assert result == sorted(original, reverse=True)


def test_generate_nearly_sorted():
    result = generate_nearly_sorted(100, seed=42)
    original = generate_sorted(100, seed=42)

    assert sorted(result) == original

    differences = sum(
        1 for a, b in zip(result, original) if a != b
    )

    assert 0 < differences <= 10


def test_generate_duplicates():
    result = generate_duplicates(100, seed=42)

    assert all(0 <= x <= 5 for x in result)
    assert len(set(result)) <= 6


@pytest.mark.parametrize("func", generators)
@pytest.mark.parametrize("n", [-1, -10])
def test_negative_size(func, n):
    with pytest.raises(ValueError):
        func(n)


@pytest.mark.parametrize("func", generators)
@pytest.mark.parametrize("n", [1.5, "10", None, True])
def test_invalid_type(func, n):
    with pytest.raises(TypeError):
        func(n)