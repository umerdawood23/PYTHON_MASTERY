"""Exercise 7: Difference of Sets
Problem Statement: Write a Python program to find all elements that are present in Set A but not in Set B.

Purpose: The difference operation is useful for identifying what is unique to one group compared to another, 
such as finding items in one inventory but not another, or users who signed up but have not yet completed onboarding.

Given Input: set_a = {1, 2, 3, 4} and set_b = {3, 4, 5, 6}
Expected Output: Difference (A - B): {1, 2}"""

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

Difference = set_a.difference(set_b)
print(f"Difference:", Difference)
