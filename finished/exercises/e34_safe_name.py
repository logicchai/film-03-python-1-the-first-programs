# Exercise 34 of 60: safe_name
# Spaces become _, and / \ : * ? are removed.
# Example: safe_name('my report?.csv') gives 'my_report.csv'
# Stuck for twenty minutes? python3 try_it.py hint 34


def safe_name(file_name):
    import re
    return re.sub(r"[/\\:*?]", "", file_name).replace(" ", "_")
