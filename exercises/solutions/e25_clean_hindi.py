# Exercise 25 of 60: clean_hindi
# Remove . , ( ) and keep every other sign, the Hindi vowel signs too.
# Example: clean_hindi('सूरत मिल्स.') gives 'सूरत मिल्स'
# Stuck for twenty minutes? python3 try_it.py hint 25


def clean_hindi(name):
    import re
    return " ".join(re.sub(r"[.,()]", "", name).split())
