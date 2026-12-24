# Exercise 37 of 60: chunks
# Cut the list into pieces of this size; the last one may be shorter.
# Example: chunks([1, 2, 3, 4, 5], 2) gives [[1, 2], [3, 4], [5]]
# Stuck for twenty minutes? python3 try_it.py hint 37


def chunks(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]
