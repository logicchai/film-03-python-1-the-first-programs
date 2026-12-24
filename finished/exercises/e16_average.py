# Exercise 16 of 60: average
# Return the average; for an empty list None.
# Example: average([2, 4]) gives 3
# Stuck for twenty minutes? python3 try_it.py hint 16


def average(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)
