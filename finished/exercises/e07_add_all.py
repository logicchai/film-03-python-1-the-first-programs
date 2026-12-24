# Exercise 7 of 60: add_all
# Add all numbers with a loop, without sum(). An empty list gives 0.
# Example: add_all([100, 200, 300]) gives 600
# Stuck for twenty minutes? python3 try_it.py hint 7


def add_all(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total
