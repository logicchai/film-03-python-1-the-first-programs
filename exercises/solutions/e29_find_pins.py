# Exercise 29 of 60: find_pins
# Return all numbers of exactly six digits, as a list of texts.
# Example: find_pins('Surat 395003, bill 1234567, Pune 411001') gives ['395003', '411001']
# Stuck for twenty minutes? python3 try_it.py hint 29


def find_pins(text):
    import re
    return re.findall(r"\b\d{6}\b", text)
