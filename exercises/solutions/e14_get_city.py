# Exercise 14 of 60: get_city
# Return the city of the company dictionary; if there is none, return "unknown".
# Example: get_city({'name': 'A', 'city': 'Surat'}) gives 'Surat'
# Stuck for twenty minutes? python3 try_it.py hint 14


def get_city(company):
    return company.get("city", "unknown")
