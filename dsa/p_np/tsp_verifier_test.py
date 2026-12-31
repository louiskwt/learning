import pytest
from tsp_verifier import verify_tsp

run_cases = [
    pytest.param([[0, 394], [394, 0]], 3458, [0, 1], True, id="two-cities"),
    pytest.param(
        [[0, 911, 430], [911, 0, 41], [430, 41, 0]],
        3104,
        [1, 2, 0],
        True,
        id="three-cities",
    ),
    pytest.param(
        [[0, 10, 1], [10, 0, 1], [1, 1, 0]],
        9,
        [0, 2, 1],
        True,
        id="short-path",
    ),
    pytest.param(
        [[0, 1, 100], [1, 0, 1], [100, 1, 0]],
        50,
        [0, 2, 1],
        False,
        id="long-path-short-column",
    ),
]

submit_cases = [
    pytest.param(
        [[0, 1], [1, 0]],
        1,
        [0, 1],
        False,
        marks=pytest.mark.submit,
        id="equal-to-limit",
    ),
    pytest.param(
        [
            [0, 988, 523, 497],
            [988, 0, 414, 940],
            [523, 414, 0, 802],
            [497, 940, 802, 0],
        ],
        1060,
        [1, 0, 2, 3],
        False,
        marks=pytest.mark.submit,
        id="four-cities-over-limit",
    ),
    pytest.param(
        [
            [0, 310, 991, 488, 366],
            [310, 0, 597, 913, 929],
            [991, 597, 0, 223, 516],
            [488, 913, 223, 0, 142],
            [366, 929, 516, 142, 0],
        ],
        3399,
        [0, 1, 3, 4, 2],
        True,
        marks=pytest.mark.submit,
        id="five-cities-valid",
    ),
    pytest.param(
        [
            [0, 143, 773, 97, 633, 818],
            [143, 0, 256, 931, 545, 722],
            [773, 256, 0, 829, 616, 923],
            [97, 931, 829, 0, 150, 317],
            [633, 545, 616, 150, 0, 101],
            [818, 722, 923, 317, 101, 0],
        ],
        1480,
        [0, 3, 2, 4, 5, 1],
        False,
        marks=pytest.mark.submit,
        id="six-cities-over-limit",
    ),
    pytest.param(
        [
            [0, 1, 1],
            [1, 0, 100],
            [1, 100, 0],
        ],
        50,
        [0, 1],
        False,
        marks=pytest.mark.submit,
        id="incomplete-path",
    ),
]


@pytest.mark.parametrize(
    ("paths", "dist", "actual_path", "expected_output"),
    run_cases + submit_cases,
)
def test_verify_tsp(paths, dist, actual_path, expected_output):
    print("\n---------------------------------")
    print("Paths:")
    for row in paths:
        print(row)
    print(f"Checking for a path shorter than {dist}")
    print(f"Using path: {actual_path}")
    result = verify_tsp(paths, dist, actual_path)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    assert result == expected_output
