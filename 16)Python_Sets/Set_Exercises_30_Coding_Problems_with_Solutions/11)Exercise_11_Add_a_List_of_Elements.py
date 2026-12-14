"""Exercise 11: Add a List of Elements
Problem Statement: Write a Python program to add multiple elements from a list into an existing 
set using the .update() method.

Purpose: This exercise demonstrates how to efficiently bulk-add items to a set from another iterable. 
The .update() method is preferable to calling .add() in a loop when you have a collection 
of items ready to merge, and it automatically handles duplicates.

Given Input: fruits = {"apple", "banana"} and new_fruits = ["cherry", "mango", "apple"]"""

fruits = {"apple", "banana"}
new_fruits = ["cherry", "mango", "apple"]
fruits.update(new_fruits)
print(fruits)