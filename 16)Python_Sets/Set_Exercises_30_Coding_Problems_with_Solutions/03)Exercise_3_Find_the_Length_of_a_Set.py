"""Exercise 3: Find the Length of a Set
Problem Statement: Write a Python program to determine how many elements are in a set 
without using the built-in len() function.

Purpose: This exercise strengthens your understanding of iteration and manual counting logic. While len() is convenient, 
building a counter loop reinforces how Python traverses collections internally and prepares you for situations where custom 
counting logic is required.
Given Input: animals = {"cat", "dog", "bird", "fish"}
Expected Output: Length of set: 4"""

animals = {"cat", "dog", "bird", "fish"}

count = 0
for _ in animals:
    count +=1

print("Lenght of sets:", count)