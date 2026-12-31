import pytest
from verifying import get_num_guesses

run_cases = [
    pytest.param(1, 26, id="length-one"),
    pytest.param(2, 702, id="length-two"),
    pytest.param(3, 18278, id="length-three"),
]

submit_cases = [
    pytest.param(4, 475254, marks=pytest.mark.submit, id="length-four"),
    pytest.param(5, 12356630, marks=pytest.mark.submit, id="length-five"),
    pytest.param(6, 321272406, marks=pytest.mark.submit, id="length-six"),
    pytest.param(7, 8353082582, marks=pytest.mark.submit, id="length-seven"),
    pytest.param(8, 217180147158, marks=pytest.mark.submit, id="length-eight"),
    pytest.param(9, 5646683826134, marks=pytest.mark.submit, id="length-nine"),
]


@pytest.mark.parametrize(("input_value", "expected_output"), run_cases + submit_cases)
def test_get_num_guesses(input_value, expected_output):
    print("\n---------------------------------")
    print(f"Input: {input_value}")
    result = get_num_guesses(input_value)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    assert result == expected_output
