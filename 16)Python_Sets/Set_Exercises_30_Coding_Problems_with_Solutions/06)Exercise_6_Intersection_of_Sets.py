"""Exercise 6: Intersection of Sets
Problem Statement: Write a Python program to find all elements that are common to both
sets.

Purpose: The intersection operation is widely used in filtering, data comparison, and finding overlaps 
between datasets, such as identifying shared customers, tags, or features across two groups."""

set_a = {1,2,3,4}
set_b = {3,4,5,6}
Intersection = set_a.intersection(set_b)
print(f"Intersection: ", Intersection)