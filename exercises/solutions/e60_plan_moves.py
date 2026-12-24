# Exercise 60 of 60: plan_moves
# Do not move anything, only plan: return [name, folder] for each file, folder = ending in small letters, or "look_at" without an ending. Sorted by name.
# Example: plan_moves(['b.CSV', 'a.json', 'c']) gives [['a.json', 'json'], ['b.CSV', 'csv'], ['c', 'look_at']]
# Stuck for twenty minutes? python3 try_it.py hint 60


def plan_moves(names):
    out = []
    for n in sorted(names):
        end = n.rsplit(".", 1)[1].lower() if "." in n else ""
        out.append([n, end or "look_at"])
    return out
