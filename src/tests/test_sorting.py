import pytest

from algorithms.sorting import insertion_sort, merge_sort


@pytest.mark.parametrize("func", [insertion_sort, merge_sort])
@pytest.mark.parametrize("arr, expected", [
    ([], []),
    ([67], [67]),
    ([42, 49, 52, 67], [42, 49, 52, 67]),
    ([1337, 777, 404, 228], [228, 404, 777, 1337]),
    ([67, 49, 69, 52], [49, 52, 67, 69]),
    ([67, 52, 67, 49, 52], [49, 52, 52, 67, 67]),
    ([-67, -42, -228, -52], [-228, -67, -52, -42]),
    ([0, -52, 777, -67, 404], [-67, -52, 0, 404, 777]),
    ([67, 67, 67, 67], [67, 67, 67, 67]),
])
def test_sorting(func, arr, expected):
    assert func(arr) == expected


@pytest.mark.parametrize("func", [insertion_sort, merge_sort])
@pytest.mark.parametrize("arr", [
    [],
    [52],
    [67, 404, 49, 228],
])
def test_original_list_unchanged(func, arr):
    original = arr.copy()
    result = func(arr)

    assert arr == original
    assert result is not arr


@pytest.mark.parametrize("func", [insertion_sort, merge_sort])
@pytest.mark.parametrize("arr, key, expected", [
    ([-67, 52, -49, 228], abs, [-49, 52, -67, 228]),
    (["скибиди", "кот", "я"], len, ["я", "кот", "скибиди"]),
    ([52, 1337, 67, 404], lambda x: -x, [1337, 404, 67, 52]),
    ([67, 49, 52], None, [49, 52, 67]),
])
def test_sorting_key(func, arr, key, expected):
    assert func(arr, key=key) == expected


@pytest.mark.parametrize("func", [insertion_sort, merge_sort])
def test_sorting_stability(func):
    arr = [
        ("Анна", 67),
        ("Иван", 52),
        ("Мария", 67),
        ("Олег", 52),
    ]

    expected = [
        ("Иван", 52),
        ("Олег", 52),
        ("Анна", 67),
        ("Мария", 67),
    ]

    result = func(arr, key=lambda x: x[1])

    assert result == expected


@pytest.mark.parametrize("func", [insertion_sort, merge_sort])
def test_incompatible_types(func):
    with pytest.raises(TypeError):
        func([67, "пятьдесят два", 49])