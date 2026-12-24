# Exercise 9 of 60: bill_share
# Share the bill. If people is smaller than 1, return None.
# Example: bill_share(1200, 3) gives 400
# Stuck for twenty minutes? python3 try_it.py hint 9


def bill_share(bill, people):
    if people < 1:
        return None
    return bill / people
