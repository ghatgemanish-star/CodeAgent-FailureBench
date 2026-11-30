import pytest
from solution import chunk_list

def test_chunks(): assert chunk_list([1,2,3,4,5],2) == [[1,2],[3,4],[5]]

def test_empty(): assert chunk_list([],3) == []

def test_invalid():
    with pytest.raises(ValueError): chunk_list([1],0)

def test_negative_size():
    with pytest.raises(ValueError): chunk_list([1], -1)
