# Exercise 21 of 60: count_kinds
# Count csv, xlsx, json and other. Return a dictionary with all four, 0 too.
# Example: count_kinds(['a.csv', 'B.CSV', 'c.xlsx', 'd.json', 'e.txt']) gives {'csv': 2, 'xlsx': 1, 'json': 1, 'other': 1}
# Stuck for twenty minutes? python3 try_it.py hint 21


def count_kinds(names):
    counts = {"csv": 0, "xlsx": 0, "json": 0, "other": 0}
    for name in names:
        end = name.lower().rsplit(".", 1)[-1] if "." in name else ""
        counts[end if end in ("csv", "xlsx", "json") else "other"] += 1
    return counts
