# Exercise 49 of 60: error_name
# Return the name of the error: the word before the colon in the last line that is not empty.
# Example: error_name('Traceback (most recent call last):\n  File "a.py", line 3\nValueError: bad\n\n') gives 'ValueError'
# Stuck for twenty minutes? python3 try_it.py hint 49


def error_name(traceback_text):
    return traceback_text.strip().splitlines()[-1].split(":")[0]
