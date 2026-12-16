
from game import compare_numbers

def test_all_digits_correct():
    assert compare_numbers(1234, 1234) == [4, 0]

def test_all_digits_wrong_position():
    assert compare_numbers(1234, 4321) == [0, 4]

def test_no_matching_digits():
    assert compare_numbers(1234, 5678) == [0, 0]