from solution import remove_vowels

def test_lower(): assert remove_vowels('education') == 'dctn'

def test_upper(): assert remove_vowels('HELLO') == 'HLL'

def test_mixed(): assert remove_vowels('Python') == 'Pythn'
