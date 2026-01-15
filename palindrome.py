def check_palindrome(text):
    if text == text[::-1]:
        return "The string is a palindrome."
    else:
        return "The string is not a palindrome."
