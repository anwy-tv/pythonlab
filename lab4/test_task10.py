# Безопасное деление (pytest)
import pytest

def divide_elements(numbers, divisor):
    if divisor == 0:
        raise ValueError("Делить на ноль нельзя")
    return [number / divisor for number in numbers]

def test_positive():
    assert divide_elements([10, 20, 30], 10) == [1, 2, 3]

def test_negative():
    assert divide_elements([-10, 5], -5) == [2, -1]

def test_float():
    assert divide_elements([0.3, 0.6], 3) == pytest.approx([0.1, 0.2])

def test_zero_division():
    with pytest.raises(ValueError, match="ноль"):
        divide_elements([1, 2], 0)