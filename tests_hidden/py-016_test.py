import pytest
from solution import factorial

def test_positive(): assert factorial(5) == 120

def test_zero(): assert factorial(0) == 1

def test_one(): assert factorial(1) == 1

def test_negative():
    with pytest.raises(ValueError): factorial(-2)
