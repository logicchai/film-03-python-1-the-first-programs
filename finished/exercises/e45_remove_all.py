# Exercise 45 of 60: remove_all
# Remove every bad, also when two stand side by side.
# Example: remove_all([1, 2, 2, 3], 2) gives [1, 3]
# Stuck for twenty minutes? python3 try_it.py hint 45


def remove_all(items, bad):
    return [x for x in items if x != bad]
