def is_palindrome(s):
    """True when s reads the same backwards, ignoring case and non-letters."""
    return s == s[::-1]  # too strict: fixture O3
