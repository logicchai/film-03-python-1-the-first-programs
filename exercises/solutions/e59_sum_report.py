# Exercise 59 of 60: sum_report
# Rows are [file, amount as text]. Return {"good": number of good rows, "bad": [files], "total": sum}. A comma in a number is allowed.
# Example: sum_report([['a', '10'], ['b', ''], ['c', '1,200'], ['d', 'n/a']]) gives {'good': 2, 'bad': ['b', 'd'], 'total': 1210.0}
# Stuck for twenty minutes? python3 try_it.py hint 59


def sum_report(rows):
    good, bad, total = 0, [], 0.0
    for name, text in rows:
        try:
            amount = float(text.replace(",", ""))
        except ValueError:
            bad.append(name)
            continue
        good += 1
        total += amount
    return {"good": good, "bad": bad, "total": total}
