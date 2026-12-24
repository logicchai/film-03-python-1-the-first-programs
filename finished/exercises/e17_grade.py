# Exercise 17 of 60: grade
# 75 and more: "A"; 50 and more: "B"; 35 and more: "C"; otherwise "again".
# Example: grade(75) gives 'A'
# Stuck for twenty minutes? python3 try_it.py hint 17


def grade(marks):
    if marks >= 75:
        return "A"
    if marks >= 50:
        return "B"
    if marks >= 35:
        return "C"
    return "again"
