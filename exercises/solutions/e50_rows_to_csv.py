# Exercise 50 of 60: rows_to_csv
# Rows are dictionaries with the same keys. Return the CSV text with heading, lines end with "\n".
# Example: rows_to_csv([{'name': 'Foods, Asha', 'n': 1}]) gives 'name,n\n"Foods, Asha",1\n'
# Stuck for twenty minutes? python3 try_it.py hint 50


def rows_to_csv(rows):
    import csv, io
    if not rows:
        return ""
    out = io.StringIO()
    w = csv.DictWriter(out, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()
