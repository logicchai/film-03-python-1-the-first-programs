# Exercise 38 of 60: group_first
# Dictionary: first letter (small) to the list of words, in their order.
# Example: group_first(['Asha', 'amit', 'Ravi']) gives {'a': ['Asha', 'amit'], 'r': ['Ravi']}
# Stuck for twenty minutes? python3 try_it.py hint 38


def group_first(words):
    out = {}
    for w in words:
        out.setdefault(w[0].lower(), []).append(w)
    return out
