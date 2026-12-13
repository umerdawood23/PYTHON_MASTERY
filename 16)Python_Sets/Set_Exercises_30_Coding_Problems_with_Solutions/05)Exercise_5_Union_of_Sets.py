"""Exercise 5: Union of Sets
Problem Statement: Write a Python program to combine two sets into one, 
containing all unique elements from both sets.


Purpose: This exercise introduces the union operation, 
a fundamental concept in set theory and database-style data merging. 
It is commonly used when aggregating data from multiple 
sources while automatically eliminating duplicates."""

set_1 = {1,2,3,4}
set_2 = {3,4,5,6}
Union = set_1.union(set_2)
print(f"Union:", Union)