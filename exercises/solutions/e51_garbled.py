# Exercise 51 of 60: garbled
# Hindi was read with the wrong code book (cp1252 instead of utf-8). Return the right text; if it cannot be repaired, the text as it was.
# Example: garbled('à¤¸à¥‚à¤°à¤¤') gives 'सूरत'
# Stuck for twenty minutes? python3 try_it.py hint 51


def garbled(text):
    try:
        return text.encode("cp1252").decode("utf-8")
    except UnicodeError:
        return text
