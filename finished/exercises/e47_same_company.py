# Exercise 47 of 60: same_company
# a and b have name and city. Clean both texts (small letters, no dots, single spaces). True only if the cleaned names AND the cleaned cities are equal.
# Example: same_company({'name': 'A.B. Foods', 'city': 'Surat'}, {'name': 'ab  foods', 'city': 'surat'}) gives True
# Stuck for twenty minutes? python3 try_it.py hint 47


def same_company(a, b):
    def clean(t):
        return " ".join(t.lower().replace(".", "").split())
    return clean(a["name"]) == clean(b["name"]) and clean(a["city"]) == clean(b["city"])
