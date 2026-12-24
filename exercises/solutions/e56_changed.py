# Exercise 56 of 60: changed
# Two dictionaries. Return a sorted list of the keys that are new, gone or have another value.
# Example: changed({'a': 1, 'b': 2, 'c': None}, {'a': 1, 'b': 3, 'd': 4}) gives ['b', 'c', 'd']
# Stuck for twenty minutes? python3 try_it.py hint 56


def changed(old, new):
    none = object()
    return sorted(k for k in set(old) | set(new) if old.get(k, none) != new.get(k, none))
