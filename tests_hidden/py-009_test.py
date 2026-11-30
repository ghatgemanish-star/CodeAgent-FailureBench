from solution import is_anagram

def test_true(): assert is_anagram('Dormitory','Dirty room') is True

def test_false(): assert is_anagram('hello','world') is False

def test_case(): assert is_anagram('Listen','Silent') is True
