from solution import is_sorted

def test_sorted(): assert is_sorted([1,2,2,3]) is True

def test_unsorted(): assert is_sorted([1,3,2]) is False

def test_single(): assert is_sorted([1]) is True

def test_empty(): assert is_sorted([]) is True
