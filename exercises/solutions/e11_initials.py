# Exercise 11 of 60: initials
# Return the first letters in capitals: "asha devi" gives "AD".
# Example: initials('asha devi') gives 'AD'
# Stuck for twenty minutes? python3 try_it.py hint 11


def initials(full_name):
    return "".join(w[0].upper() for w in full_name.split())
