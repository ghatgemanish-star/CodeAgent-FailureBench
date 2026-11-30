from solution import unique_preserve_order

def test_duplicates(): assert unique_preserve_order([3,1,3,2,1]) == [3,1,2]

def test_empty(): assert unique_preserve_order([]) == []

def test_strings(): assert unique_preserve_order(['a','b','a']) == ['a','b']
