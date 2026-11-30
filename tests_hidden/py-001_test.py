from solution import calculate_average

def test_positive(): assert calculate_average([2, 4]) == 3

def test_negative(): assert calculate_average([10, -10]) == 0

def test_all_negative(): assert calculate_average([-2, -4]) == -3

def test_empty(): assert calculate_average([]) == 0
