# Exercise 46 of 60: to_amount
# Return a float, or None for None, "", "-" and "n/a". Any other text that is no number shall raise ValueError.
# Example: to_amount(None) gives None
# Stuck for twenty minutes? python3 try_it.py hint 46


def to_amount(value):
    if value is None or str(value).strip().lower() in ("", "-", "n/a"):
        return None
    return float(str(value).replace(",", ""))
