# Exercise 52 of 60: date_order
# All dates come from one source, "a/b/year". Return "day first", "month first", "unclear" or "mixed".
# Example: date_order(['03/04/2026', '25/04/2026']) gives 'day first'
# Stuck for twenty minutes? python3 try_it.py hint 52


def date_order(dates):
    day = any(int(d.split("/")[0]) > 12 for d in dates)
    month = any(int(d.split("/")[1]) > 12 for d in dates)
    if day and month:
        return "mixed"
    return "day first" if day else "month first" if month else "unclear"
