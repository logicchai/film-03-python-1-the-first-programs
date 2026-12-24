# Exercise 8 of 60: count_letter
# How often is the letter in the text? Big and small letters count as the same.
# Example: count_letter('Banana', 'a') gives 3
# Stuck for twenty minutes? python3 try_it.py hint 8


def count_letter(text, letter):
    return text.lower().count(letter.lower())
