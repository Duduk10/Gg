"""Small utility functions."""


def average(numbers):
    """Return the arithmetic mean of numbers. Return 0.0 for an empty list."""
    return sum(numbers) / len(numbers)


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards.

    Ignore case, spaces and punctuation.
    """
    return text == text[::-1]


def fizzbuzz(n):
    """Return a list for 1..n inclusive: 'Fizz' for multiples of 3,
    'Buzz' for multiples of 5, 'FizzBuzz' for both, else the number as str."""
    result = []
    for i in range(1, n):
        if i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        elif i % 15 == 0:
            result.append("FizzBuzz")
        else:
            result.append(str(i))
    return result


def factorial(n):
    """Return n! for n >= 0. Raise ValueError for negative n."""
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 0
    for i in range(1, n + 1):
        result *= i
    return result
