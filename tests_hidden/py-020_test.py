from solution import validate_password

def test_valid(): assert validate_password('Strong123') is True

def test_no_upper(): assert validate_password('strong123') is False

def test_no_digit(): assert validate_password('StrongPass') is False

def test_special_allowed(): assert validate_password('Strong!23') is True
