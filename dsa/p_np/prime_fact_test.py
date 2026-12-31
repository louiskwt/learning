import pytest
from prime_fact import prime_factors

run_cases = [
    pytest.param(8, [2, 2, 2], id="eight"),
    pytest.param(10, [2, 5], id="ten"),
    pytest.param(24, [2, 2, 2, 3], id="twenty-four"),
    pytest.param(13, [13], id="prime"),
]

submit_cases = [
    pytest.param(49, [7, 7], marks=pytest.mark.submit, id="forty-nine"),
    pytest.param(77, [7, 11], marks=pytest.mark.submit, id="seventy-seven"),
    pytest.param(4, [2, 2], marks=pytest.mark.submit, id="four"),
    pytest.param(
        64,
        [2, 2, 2, 2, 2, 2],
        marks=pytest.mark.submit,
        id="sixty-four",
    ),
    pytest.param(63, [3, 3, 7], marks=pytest.mark.submit, id="sixty-three"),
    pytest.param(36, [2, 2, 3, 3], marks=pytest.mark.submit, id="thirty-six"),
    pytest.param(27, [3, 3, 3], marks=pytest.mark.submit, id="twenty-seven"),
]


@pytest.mark.parametrize(("input_value", "expected_output"), run_cases + submit_cases)
def test_prime_factors(input_value, expected_output):
    print("\n---------------------------------")
    print(f"Input: {input_value}")
    result = prime_factors(input_value)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    assert all(isinstance(x, int) for x in result)
    assert result == expected_output
