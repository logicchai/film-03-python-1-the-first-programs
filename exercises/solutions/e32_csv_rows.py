# Exercise 32 of 60: csv_rows
# The text is a CSV with a heading. Return a list of dictionaries.
# Example: csv_rows('name,city\n"Foods, Asha",Surat') gives [{'name': 'Foods, Asha', 'city': 'Surat'}]
# Stuck for twenty minutes? python3 try_it.py hint 32


def csv_rows(text):
    import csv
    return list(csv.DictReader(text.splitlines()))
