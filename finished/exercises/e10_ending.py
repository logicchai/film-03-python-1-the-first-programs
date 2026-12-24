# Exercise 10 of 60: ending
# Return the ending in small letters without the dot; no dot: an empty text.
# Example: ending('a.csv') gives 'csv'
# Stuck for twenty minutes? python3 try_it.py hint 10


def ending(file_name):
    if "." not in file_name:
        return ""
    return file_name.rsplit(".", 1)[1].lower()
