from solution import count_words

def test_basic(): assert count_words('Hello world') == 2

def test_spaces(): assert count_words('  hello   world  ') == 2

def test_punctuation(): assert count_words('Hello, world! hello.') == 3

def test_empty(): assert count_words('') == 0
