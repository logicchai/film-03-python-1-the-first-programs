# Exercise 12 of 60: positive_only
# Return a new list with only the numbers above 0.
# Example: positive_only([1, -2, 3, 0]) gives [1, 3]
# Stuck for twenty minutes? python3 try_it.py hint 12


def positive_only(numbers):
    return [n for n in numbers if n > 0]
