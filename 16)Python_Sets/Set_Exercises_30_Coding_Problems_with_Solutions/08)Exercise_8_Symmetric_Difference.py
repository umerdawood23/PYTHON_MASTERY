"""Exercise 8: Symmetric Difference
Problem Statement: Write a Python program to find all elements that are in either Set A or Set B, but not in both.

Purpose: The symmetric difference is useful when you need to identify what is exclusive to each group, 
such as finding products carried by one store but not the other, or detecting changes between two versions of a dataset."""

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

Symmetric_Difference = set_a.symmetric_difference(set_b)
print(Symmetric_Difference)
