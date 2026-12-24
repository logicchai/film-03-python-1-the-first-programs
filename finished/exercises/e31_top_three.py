# Exercise 31 of 60: top_three
# Return the names of the three biggest amounts, biggest first.
# Example: top_three([{'name': 'a', 'amount': 1}, {'name': 'b', 'amount': 9}, {'name': 'c', 'amount': 5}, {'name': 'd', 'amount': 7}]) gives ['b', 'd', 'c']
# Stuck for twenty minutes? python3 try_it.py hint 31


def top_three(companies):
    order = sorted(companies, key=lambda c: c["amount"], reverse=True)
    return [c["name"] for c in order[:3]]
