# Exercise 15 of 60: countdown
# Return the list start, start-1 ... 1.
# Example: countdown(3) gives [3, 2, 1]
# Stuck for twenty minutes? python3 try_it.py hint 15


def countdown(start):
    return list(range(start, 0, -1))
