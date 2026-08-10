from stats import clamp, average

def test_clamp_within_range():
    assert clamp(5, 0, 10) == 5

def test_clamp_above_range():
    assert clamp(15, 0, 10) == 10

def test_clamp_below_range():
    assert clamp(-5, 0, 10) == 0

def test_average_basic():
    assert average([2, 4, 6]) == 4
