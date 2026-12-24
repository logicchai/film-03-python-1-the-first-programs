# Exercise 30 of 60: missing_names
# Return a sorted list of the names that came in but did not go out.
# Example: missing_names(['a', 'b', 'c'], ['b']) gives ['a', 'c']
# Stuck for twenty minutes? python3 try_it.py hint 30


def missing_names(came_in, went_out):
    return sorted(set(came_in) - set(went_out))
