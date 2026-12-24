# Exercise 58 of 60: hide_phone
# Replace every number of exactly ten digits by ten x, for a log.
# Example: hide_phone('call 0000000000 now') gives 'call xxxxxxxxxx now'
# Stuck for twenty minutes? python3 try_it.py hint 58


def hide_phone(text):
    import re
    return re.sub(r"\b\d{10}\b", "x" * 10, text)
