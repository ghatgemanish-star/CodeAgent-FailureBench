from solution import merge_dicts

def test_merge(): assert merge_dicts({'a':1},{'b':2}) == {'a':1,'b':2}

def test_override_without_mutation():
    a={'x':1}; out=merge_dicts(a,{'x':9}); assert out == {'x':9}; assert a == {'x':1}
