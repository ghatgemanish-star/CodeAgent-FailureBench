from solution import safe_divide

def test_normal(): assert safe_divide(8, 2) == 4

def test_fraction(): assert safe_divide(5, 2) == 2.5

def test_zero_denominator(): assert safe_divide(5, 0) is None
