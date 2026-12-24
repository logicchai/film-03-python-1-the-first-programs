# Exercise 26 of 60: read_date
# Day/month/year to year-month-day: "03/04/2026" gives "2026-04-03".
# Example: read_date('03/04/2026') gives '2026-04-03'
# Stuck for twenty minutes? python3 try_it.py hint 26


def read_date(text):
    from datetime import datetime
    return datetime.strptime(text, "%d/%m/%Y").strftime("%Y-%m-%d")
