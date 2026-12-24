# Exercise 48 of 60: last_error
# The log has many lines. Return the last line that contains ERROR, or None.
# Example: last_error('ok\nERROR a\nok\nERROR b\nok') gives 'ERROR b'
# Stuck for twenty minutes? python3 try_it.py hint 48


def last_error(log):
    for line in reversed(log.splitlines()):
        if "ERROR" in line:
            return line
    return None
