# Exercise 53 of 60: where_lost
# Stations are [name, count] in order. Return the name of the first station where the count is smaller than before, or None.
# Example: where_lost([['found', 200], ['read', 200], ['cleaned', 188], ['written', 188]]) gives 'cleaned'
# Stuck for twenty minutes? python3 try_it.py hint 53


def where_lost(stations):
    before = None
    for name, count in stations:
        if before is not None and count < before:
            return name
        before = count
    return None
