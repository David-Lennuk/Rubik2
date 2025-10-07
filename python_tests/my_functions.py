def add_numbers(a, b):
    """Add two numbers together"""
    return a + b


def multiply_numbers(a, b):
    """Multiply two numbers"""
    return a * b


def is_even(number):
    """Check if a number is even"""
    return number % 2 == 0


def reverse_string(text):
    """Reverse a string"""
    if text is None:
        raise TypeError("text cannot be None")
    return text[::-1]


def count_vowels(text):
    """Count vowels in a string (a, e, i, o, u - case insensitive)"""
    if text is None:
        raise TypeError("text cannot be None")
    vowels = set("aeiou")
    return sum(1 for ch in text.lower() if ch in vowels)


def factorial(n):
    """Calculate factorial of n (n!)"""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_palindrome(text):
    """Check if text reads the same forwards and backwards"""
    if text is None:
        raise TypeError("text cannot be None")
    return text == text[::-1]


def find_max(numbers):
    """Find the largest number in a list"""
    if not numbers:
        raise ValueError("Cannot find max of empty list")
    max_num = numbers[0]
    for num in numbers[1:]:
        if num > max_num:
            max_num = num
    return max_num


def remove_duplicates(items):
    """Remove duplicate items from a list"""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def validate_email(email):
    """Check if email format is valid (contains @ and .)"""
    if not isinstance(email, str):
        return False
    if "@" not in email or "." not in email:
        return False
    if email.count("@") != 1:
        return False
    if " " in email:
        return False
    return True
