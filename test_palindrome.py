from palindrome import check_palindrome

def test_palindrome_true():
    assert check_palindrome("madam") == "The string is a palindrome."

def test_palindrome_false():
    assert check_palindrome("hello") == "The string is not a palindrome."

def test_empty_string():
    assert check_palindrome("") == "The string is a palindrome."
