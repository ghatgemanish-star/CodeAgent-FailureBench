from solution import safe_get

def test_nested(): assert safe_get({'a':{'b':3}},['a','b']) == 3

def test_missing(): assert safe_get({'a':{}},['a','x'],0) == 0

def test_empty_path(): assert safe_get({'a':1},[]) == {'a':1}
