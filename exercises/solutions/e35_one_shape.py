# Exercise 35 of 60: one_shape
# Return name (stripped), city (stripped) and amount (float). The amount may be text or a number.
# Example: one_shape({'name': ' A ', 'city': 'Pune ', 'amount': '1,200', 'more': 1}) gives {'name': 'A', 'city': 'Pune', 'amount': 1200.0}
# Stuck for twenty minutes? python3 try_it.py hint 35


def one_shape(row):
    return {"name": row["name"].strip(), "city": row["city"].strip(), "amount": float(str(row["amount"]).replace(",", ""))}
