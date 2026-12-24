# Exercise 36 of 60: month_totals
# Rows are [date "2026-04-03", amount]. Return "2026-04" to the sum.
# Example: month_totals([['2026-04-03', 5], ['2026-04-30', 5], ['2026-05-01', 1]]) gives {'2026-04': 10, '2026-05': 1}
# Stuck for twenty minutes? python3 try_it.py hint 36


def month_totals(rows):
    out = {}
    for day, amount in rows:
        out[day[:7]] = out.get(day[:7], 0) + amount
    return out
