"""Exercise 21: Find Common Elements in Lists
Practice Problem: Write a Python program to find the common elements between two lists by converting 
them to sets and using the intersection operation.
Exercise Purpose: Learn to convert lists with set() and intersect them with &, so you can compare 
long lists quickly and without duplicates.

Given Input: list1 = [1, 2, 3, 4, 5, 3, 2] and list2 = [3, 4, 5, 6, 7, 4, 5]
Expected Output: common = {3, 4, 5}"""

list1 = [1, 2, 3, 4, 5, 3, 2]
list2 = [3, 4, 5, 6, 7, 4, 5]

Set_1 = set(list1)
Set_2 = set(list2)

print(type(Set_1))
print(type(Set_2))

print(Set_1)
print(Set_2)

common = Set_1.intersection(Set_2)
print(common)
print(type(common))