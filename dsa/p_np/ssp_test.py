import pytest
from ssp import subset_sum

run_cases = [
    pytest.param([3, 34, 4, 12, 5, 2], 9, True, id="subset-found"),
    pytest.param([1, 2, 3], 7, False, id="subset-not-found"),
]

submit_cases = [
    pytest.param(
        [2, 3, 4],
        9,
        True,
        marks=pytest.mark.submit,
        id="three-element-subset",
    ),
    pytest.param(
        [2, 3],
        4,
        False,
        marks=pytest.mark.submit,
        id="cannot-reuse-element",
    ),
    pytest.param(
        [1, 2, 3, 8, 9, 10],
        7,
        False,
        marks=pytest.mark.submit,
        id="small-missing-target",
    ),
    pytest.param(
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        15,
        True,
        marks=pytest.mark.submit,
        id="consecutive-numbers",
    ),
    pytest.param(
        [3, 2, 7, 1], 6, True, marks=pytest.mark.submit, id="unordered-numbers"
    ),
    pytest.param(
        [10, 20, 30, 40, 50],
        60,
        True,
        marks=pytest.mark.submit,
        id="multiples-of-ten",
    ),
    pytest.param(
        [1, 2, 3, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25],
        500,
        False,
        marks=pytest.mark.submit,
        id="large-missing-target",
    ),
]


@pytest.mark.parametrize(
    ("nums", "target", "expected_output"), run_cases + submit_cases
)
def test_subset_sum(nums, target, expected_output):
    print("\n---------------------------------")
    print(f"Nums: {nums}")
    print(f"Target: {target}")
    print(f"Expected Output: {expected_output}")
    result = subset_sum(nums, target)
    print(f"Actual Output: {result}")
    assert result == expected_output
