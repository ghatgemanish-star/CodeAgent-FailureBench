from solution import group_by_parity

def test_mix(): assert group_by_parity([1,2,3,4]) == {'even':[2,4], 'odd':[1,3]}

def test_empty(): assert group_by_parity([]) == {'even':[], 'odd':[]}
