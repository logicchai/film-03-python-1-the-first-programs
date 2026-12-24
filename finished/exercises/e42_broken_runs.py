# Exercise 42 of 60: broken_runs
# Events are [run, step, time]. Sorted by time the steps of a run must be 0, 1, 2 ... Return the sorted list of the runs where they are not.
# Example: broken_runs([['ok', 0, 1], ['ok', 1, 2], ['gap', 0, 1], ['gap', 2, 2], ['twice', 0, 1], ['twice', 0, 2]]) gives ['gap', 'twice']
# Stuck for twenty minutes? python3 try_it.py hint 42


def broken_runs(events):
    runs = {}
    for run, step, when in events:
        runs.setdefault(run, []).append((when, step))
    return sorted(r for r, s in runs.items() if [x[1] for x in sorted(s, key=lambda x: x[0])] != list(range(len(s))))
