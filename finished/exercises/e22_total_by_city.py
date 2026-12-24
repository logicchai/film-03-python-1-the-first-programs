# Exercise 22 of 60: total_by_city
# Return a dictionary: city to the sum of the amounts.
# Example: total_by_city([{'city': 'Surat', 'amount': 10}, {'city': 'Pune', 'amount': 5}, {'city': 'Surat', 'amount': 1}]) gives {'Surat': 11, 'Pune': 5}
# Stuck for twenty minutes? python3 try_it.py hint 22


def total_by_city(companies):
    totals = {}
    for c in companies:
        totals[c["city"]] = totals.get(c["city"], 0) + c["amount"]
    return totals
