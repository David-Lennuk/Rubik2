import pytest
from my_functions import *

def test_add_numbers():
    """Test adding numbers"""
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1) == 0
    assert add_numbers(0, 0) == 0

def test_multiply_numbers():
    """Test multiplying numbers"""
    assert multiply_numbers(3, 4) == 12
    assert multiply_numbers(0, 5) == 0
    assert multiply_numbers(-2, 3) == -6

def test_is_even():
    """Test even number checking"""
    assert is_even(4) is True
    assert is_even(6) is True
    assert is_even(8) is True
    assert is_even(3) is False
    assert is_even(5) is False
    assert is_even(7) is False
    assert is_even(0) is True  # 0 is even
    assert is_even(-2) is True
    assert is_even(-3) is False

def test_reverse_string():
    """Test string reversal"""
    assert reverse_string("hello") == "olleh"
    assert reverse_string("abc") == "cba"
    assert reverse_string("a") == "a"
    assert reverse_string("") == ""
    assert reverse_string("race car") == "rac ecar"

def test_count_vowels():
    """Test vowel counting"""
    assert count_vowels("hello") == 2
    assert count_vowels("AEIOU") == 5
    assert count_vowels("xyz") == 0
    assert count_vowels("123") == 0
    assert count_vowels("Hello World") == 3
    assert count_vowels("") == 0

def test_factorial():
    """Test factorial calculation"""
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(3) == 6
    assert factorial(4) == 24
    assert factorial(5) == 120
    with pytest.raises(ValueError):  # assuming your function raises for negative numbers
        factorial(-1)

def test_is_palindrome():
    """Test palindrome checking"""
    assert is_palindrome("racecar") is True
    assert is_palindrome("level") is True
    assert is_palindrome("a") is True
    assert is_palindrome("") is True  # usually empty string is considered palindrome
    assert is_palindrome("hello") is False
    assert is_palindrome("abc") is False

def test_find_max():
    """Test finding maximum value"""
    assert find_max([1, 2, 3, 4, 5]) == 5
    assert find_max([-5, -10, -3]) == -3
    assert find_max([-1, 0, 2, -3]) == 2
    assert find_max([42]) == 42
    with pytest.raises(ValueError):  # assuming function raises for empty lists
        find_max([])

def test_remove_duplicates():
    """Test removing duplicates"""
    assert remove_duplicates([1, 2, 2, 3, 3, 3]) == [1, 2, 3]
    assert remove_duplicates(["a", "b", "a"]) == ["a", "b"]
    assert remove_duplicates([]) == []
    assert remove_duplicates([42]) == [42]
    assert remove_duplicates([1, "1", 1]) == [1, "1"]  # preserves order

def test_validate_email():
    """Test email validation"""
    assert validate_email("user@example.com") is True
    assert validate_email("test@domain.org") is True
    assert validate_email("userexample.com") is False
    assert validate_email("user@domain") is False
    assert validate_email("") is False
    assert validate_email("user@@example.com") is False
    assert validate_email("user @example.com") is False

def test_edge_cases():
    """Test edge cases and error handling"""
    # Very large numbers
    assert add_numbers(10**100, 10**100) == 2 * 10**100
    assert multiply_numbers(10**50, 0) == 0

    # Special characters in strings
    assert reverse_string("!@#$") == "$#@!"
    assert count_vowels("!@#$") == 0

    # None inputs — assuming functions raise errors
    with pytest.raises(TypeError):
        add_numbers(None, 5)
    with pytest.raises(TypeError):
        reverse_string(None)
    with pytest.raises(TypeError):
        count_vowels(None)
