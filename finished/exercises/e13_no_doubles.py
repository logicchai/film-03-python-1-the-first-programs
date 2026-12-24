# Exercise 13 of 60: no_doubles
# Return the items without doubles, in the order in which they first came.
# Example: no_doubles(['Surat', 'Pune', 'Surat']) gives ['Surat', 'Pune']
# Stuck for twenty minutes? python3 try_it.py hint 13


def no_doubles(items):
    seen, out = set(), []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
