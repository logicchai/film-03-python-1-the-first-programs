# Exercise 43 of 60: bit_rate
# A counter counts bytes and starts again at 0 after 2**32. Return bits a second; None if seconds is not above 0.
# Example: bit_rate(1000, 2000, 10) gives 800.0
# Stuck for twenty minutes? python3 try_it.py hint 43


def bit_rate(before, after, seconds):
    if seconds <= 0:
        return None
    more = after - before
    if more < 0:
        more += 2 ** 32
    return more * 8 / seconds
