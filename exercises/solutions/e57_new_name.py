# Exercise 57 of 60: new_name
# If the file name is taken, return name_2.csv, name_3.csv ... the first free one. Nothing is overwritten.
# Example: new_name('a.csv', []) gives 'a.csv'
# Stuck for twenty minutes? python3 try_it.py hint 57


def new_name(wanted, taken):
    if wanted not in taken:
        return wanted
    stem, end = wanted.rsplit(".", 1)
    n = 2
    while f"{stem}_{n}.{end}" in taken:
        n += 1
    return f"{stem}_{n}.{end}"
