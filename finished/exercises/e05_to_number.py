# Exercise 5 of 60: to_number
# Turn "1,200" into the number 1200.0. The comma has to go first.
# Example: to_number('1,200') gives 1200.0
# Stuck for twenty minutes? python3 try_it.py hint 5


def to_number(text):
    return float(text.replace(",", ""))
