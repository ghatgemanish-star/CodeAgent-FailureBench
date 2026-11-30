from solution import flatten_list

def test_nested(): assert flatten_list([1,[2,[3]],4]) == [1,2,3,4]

def test_empty_nested(): assert flatten_list([[],[1,[]]]) == [1]

def test_order(): assert flatten_list([[3,2],[1]]) == [3,2,1]
