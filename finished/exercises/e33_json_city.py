# Exercise 33 of 60: json_city
# The text is JSON. Return contact, city; if one of the two is missing, None.
# Example: json_city('{"contact": {"city": "Surat"}}') gives 'Surat'
# Stuck for twenty minutes? python3 try_it.py hint 33


def json_city(text):
    import json
    return json.loads(text).get("contact", {}).get("city")
