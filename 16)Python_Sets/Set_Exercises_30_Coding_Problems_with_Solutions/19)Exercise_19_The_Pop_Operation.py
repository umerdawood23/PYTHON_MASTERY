"""Exercise 19: The Pop Operation
Problem Statement: Write a Python program to remove and return an arbitrary element from a set 
using pop(), and handle the KeyError that occurs when the set is empty.
Purpose: This exercise familiarises you with the pop() method and its unpredictable nature on 
sets. It also practices defensive programming using try/except 
blocks to handle runtime errors gracefully.

Given Input: s = {100, 200, 300} and then an empty set s = set()
Expected Output:"""

s = {100, 200, 300}
popped = s.pop()
print("Popped:", popped)

s = set()
try:
    s.pop()
except KeyError as e:
    print("Error:", e)