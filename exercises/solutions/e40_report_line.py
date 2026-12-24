# Exercise 40 of 60: report_line
# Return "200 files: 195 good, 5 to look at". If good + bad is not found, return "COUNT IS WRONG".
# Example: report_line(200, 195, 5) gives '200 files: 195 good, 5 to look at'
# Stuck for twenty minutes? python3 try_it.py hint 40


def report_line(found, good, bad):
    if good + bad != found:
        return "COUNT IS WRONG"
    return f"{found} files: {good} good, {bad} to look at"
