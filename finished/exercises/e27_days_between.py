# Exercise 27 of 60: days_between
# Both are "2026-04-03". Return how many days the second is later.
# Example: days_between('2026-04-03', '2026-04-10') gives 7
# Stuck for twenty minutes? python3 try_it.py hint 27


def days_between(first, second):
    from datetime import date
    return (date.fromisoformat(second) - date.fromisoformat(first)).days
