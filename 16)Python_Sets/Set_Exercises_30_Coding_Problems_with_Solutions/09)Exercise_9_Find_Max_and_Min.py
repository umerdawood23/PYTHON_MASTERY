"""Exercise 9: Find Max and Min
Problem Statement: Write a Python program to identify the largest and smallest values in a set of numbers.
Help: Python Program to Find Smallest and Largest Number

Purpose: Finding the range boundaries of a dataset is a common task in data analysis and validation. This exercise 
also reinforces how Python’s built-in functions operate seamlessly on sets, not just lists.
Given Input: numbers = {42, 7, 19, 85, 3, 56}
Expected Output: Max: 85 and Min: 3"""

numbers = {42, 7, 19, 85, 3, 56}
Min_Num = (min(numbers))
Max_Num = (max(numbers))

print(f"Max: {Max_Num}")
print(f"Min: {Min_Num}")

