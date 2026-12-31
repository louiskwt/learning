import pytest
from tsp import tsp

run_cases = [
    pytest.param([0, 1], [[0, 394], [394, 0]], 3458, True, id="two-cities-valid"),
    pytest.param(
        [0, 1, 2],
        [[0, 911, 430], [911, 0, 41], [430, 41, 0]],
        3104,
        True,
        id="three-cities-valid",
    ),
    pytest.param(
        [0, 1],
        [[0, 394], [394, 0]],
        300,
        False,
        id="two-cities-over-limit",
    ),
]

submit_cases = [
    pytest.param(
        [0, 1],
        [[0, 394], [394, 0]],
        394,
        False,
        marks=pytest.mark.submit,
        id="two-cities-exactly-at-limit",
    ),
    pytest.param(
        [0, 1, 2, 3],
        [
            [0, 988, 523, 497],
            [988, 0, 850, 940],
            [523, 850, 0, 802],
            [497, 940, 802, 0],
        ],
        1877,
        True,
        marks=pytest.mark.submit,
        id="four-cities-valid",
    ),
    pytest.param(
        [0, 1, 2, 3, 4],
        [
            [0, 310, 991, 488, 366],
            [310, 0, 597, 913, 929],
            [991, 597, 0, 223, 516],
            [488, 913, 223, 0, 142],
            [366, 929, 516, 142, 0],
        ],
        3399,
        True,
        marks=pytest.mark.submit,
        id="five-cities-valid",
    ),
    pytest.param(
        [0, 1, 2, 3, 4, 5],
        [
            [0, 143, 773, 97, 633, 818],
            [143, 0, 256, 931, 545, 722],
            [773, 256, 0, 829, 616, 923],
            [97, 931, 829, 0, 150, 317],
            [633, 545, 616, 150, 0, 101],
            [818, 722, 923, 317, 101, 0],
        ],
        3399,
        True,
        marks=pytest.mark.submit,
        id="six-cities-valid",
    ),
    pytest.param(
        [0, 1, 2, 3, 4, 5, 6],
        [
            [0, 75, 920, 870, 700, 338, 483],
            [75, 0, 573, 103, 362, 444, 323],
            [920, 573, 0, 625, 655, 934, 209],
            [870, 103, 625, 0, 989, 565, 488],
            [700, 362, 655, 989, 0, 453, 886],
            [338, 444, 934, 565, 453, 0, 533],
            [483, 323, 209, 488, 886, 533, 0],
        ],
        2989,
        True,
        marks=pytest.mark.submit,
        id="seven-cities-valid",
    ),
    pytest.param(
        [0, 1, 2, 3, 4, 5, 6, 7],
        [
            [0, 63, 824, 940, 561, 937, 14, 95],
            [63, 0, 736, 860, 408, 727, 844, 803],
            [824, 736, 0, 684, 640, 1, 626, 505],
            [940, 860, 684, 0, 847, 888, 341, 249],
            [561, 408, 640, 847, 0, 747, 333, 720],
            [937, 727, 1, 888, 747, 0, 891, 64],
            [14, 844, 626, 341, 333, 891, 0, 195],
            [95, 803, 505, 249, 720, 64, 195, 0],
        ],
        1066,
        False,
        marks=pytest.mark.submit,
        id="eight-cities-over-limit",
    ),
    pytest.param(
        [0, 1, 2, 3, 4, 5, 6, 7, 8],
        [
            [0, 581, 227, 244, 822, 990, 145, 822, 556],
            [581, 0, 458, 93, 82, 327, 896, 520, 955],
            [227, 458, 0, 501, 111, 308, 564, 298, 723],
            [244, 93, 501, 0, 127, 560, 340, 834, 944],
            [822, 82, 111, 127, 0, 553, 208, 986, 818],
            [990, 327, 308, 560, 553, 0, 617, 560, 601],
            [145, 896, 564, 340, 208, 617, 0, 294, 455],
            [822, 520, 298, 834, 986, 560, 294, 0, 93],
            [556, 955, 723, 944, 818, 601, 455, 93, 0],
        ],
        3756,
        True,
        marks=pytest.mark.submit,
        id="nine-cities-valid",
    ),
]


@pytest.mark.parametrize(
    ("cities", "paths", "dist", "expected_output"), run_cases + submit_cases
)
def test_tsp(cities, paths, dist, expected_output):
    print("\n---------------------------------")
    print("Paths:")
    for row in paths:
        print(row)
    print(f"Checking for a path shorter than {dist}")
    result = tsp(cities, paths, dist)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    assert result == expected_output
