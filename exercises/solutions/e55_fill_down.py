# Exercise 55 of 60: fill_down
# In an Excel list the city stands only in the first row of a group, the others are None. Fill it down; rows are [city, amount].
# Example: fill_down([['Surat', 1], [None, 2], ['Pune', 3], [None, 4]]) gives [['Surat', 1], ['Surat', 2], ['Pune', 3], ['Pune', 4]]
# Stuck for twenty minutes? python3 try_it.py hint 55


def fill_down(rows):
    out, last = [], None
    for city, amount in rows:
        if city is not None:
            last = city
        out.append([last, amount])
    return out
