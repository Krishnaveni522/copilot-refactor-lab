import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([], []),
        ([7], [7]),
        ([2, -1, 2, 0], [-1, 0, 2, 2]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_returns_the_same_list_object():
    values = [3, 1, 2]

    result = bubble_sort(values)

    assert result is values


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([], 0),
        ([3], 9),
        ([1, -2, 3], 14),
        ((n for n in range(4)), 14),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
