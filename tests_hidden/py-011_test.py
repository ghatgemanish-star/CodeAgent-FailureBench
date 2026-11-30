from solution import second_largest

def test_basic(): assert second_largest([1,5,3,4]) == 4

def test_duplicates(): assert second_largest([5,5,4,4,1]) == 4

def test_missing(): assert second_largest([7]) is None

def test_all_same(): assert second_largest([2,2]) is None
