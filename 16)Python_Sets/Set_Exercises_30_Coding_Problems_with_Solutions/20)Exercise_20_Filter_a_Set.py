"""Exercise 20: Filter a Set
Problem Statement: Write a Python program to create a new set containing only the elements from 
an existing set that satisfy a condition – specifically, elements divisible by 3.

Purpose: This exercise introduces set comprehensions as a clean and readable
way to filter data. The pattern mirrors list comprehensions but produces a set, which 
automatically eliminates any duplicate results.

Given Input: numbers = {1, 2, 3, 6, 7, 9, 12, 14, 15}
Expected Output: divisible_by_3 = {3, 6, 9, 12, 15}"""

numbers = {1, 2, 3, 6, 7, 9, 12, 14, 15}

"""x for x in numbers:
    if x % 3 != 0:
       numbers.remove(x)
    elif x % 3 == 0:
        divisible_by_3 = numbers.update(x)

print(divisible_by_3)
"""
divisible_by_3 = {x for x in numbers if x % 3 == 0}

print("divisible_by_3 =", divisible_by_3)
