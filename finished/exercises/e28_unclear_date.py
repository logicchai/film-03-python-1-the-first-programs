# Exercise 28 of 60: unclear_date
# day/month or month/day? Return True if both are possible and give different days.
# Example: unclear_date('03/04/2026') gives True
# Stuck for twenty minutes? python3 try_it.py hint 28


def unclear_date(text):
    a, b, _ = text.split("/")
    return int(a) <= 12 and int(b) <= 12 and int(a) != int(b)
