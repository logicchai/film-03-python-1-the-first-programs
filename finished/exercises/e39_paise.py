# Exercise 39 of 60: paise
# You get texts such as "0.10". Return the exact sum in paise as a whole number.
# Example: paise(['0.10', '0.20']) gives 30
# Stuck for twenty minutes? python3 try_it.py hint 39


def paise(rupees):
    from decimal import Decimal
    return int(sum(Decimal(r) for r in rupees) * 100)
