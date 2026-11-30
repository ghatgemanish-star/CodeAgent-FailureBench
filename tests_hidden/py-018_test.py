from solution import slugify

def test_basic(): assert slugify('Hello World') == 'hello-world'

def test_punctuation(): assert slugify('Hello, World!') == 'hello-world'

def test_trim(): assert slugify('  Hello  ') == 'hello'

def test_symbols(): assert slugify('AI & ML: 101') == 'ai-ml-101'
