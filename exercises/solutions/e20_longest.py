# Exercise 20 of 60: longest
# Return the longest word; if two are equally long, the first one.
# Example: longest(['a', 'abc', 'ab']) gives 'abc'
# Stuck for twenty minutes? python3 try_it.py hint 20


def longest(words):
    best = ""
    for w in words:
        if len(w) > len(best):
            best = w
    return best
