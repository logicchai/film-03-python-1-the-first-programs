# Exercise 23 of 60: split_good_bad
# Return [good, bad]: good has the numbers, bad has the texts that are no numbers.
# Example: split_good_bad(['10', '1,200', 'n/a', '']) gives [[10.0, 1200.0], ['n/a', '']]
# Stuck for twenty minutes? python3 try_it.py hint 23


def split_good_bad(texts):
    good, bad = [], []
    for t in texts:
        try:
            good.append(float(t.replace(",", "")))
        except ValueError:
            bad.append(t)
    return [good, bad]
