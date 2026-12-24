# Exercise 24 of 60: clean_name
# Small letters, no dots or commas, "private" to "pvt", "limited" to "ltd", single spaces.
# Example: clean_name(' ABC Pvt. Ltd ') gives 'abc pvt ltd'
# Stuck for twenty minutes? python3 try_it.py hint 24


def clean_name(name):
    import re
    name = re.sub(r"[.,]", "", name.lower())
    name = re.sub(r"\bprivate\b", "pvt", name)
    name = re.sub(r"\blimited\b", "ltd", name)
    return " ".join(name.split())
