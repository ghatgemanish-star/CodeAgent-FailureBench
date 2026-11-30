from solution import median

def test_odd(): assert median([9,1,5]) == 5

def test_even(): assert median([1,2,8,9]) == 5

def test_empty(): assert median([]) is None

def test_no_mutation():
    x=[3,1,2]; median(x); assert x == [3,1,2]
