"""Exercise 2: Clear All Elements
Problem Statement: Write a Python program to remove all elements from a set using .clear(), 
while keeping the variable itself intact.

Purpose: This exercise shows the difference between emptying a set and deleting the variable entirely. 
Using .clear() is useful when you want to reuse the same set object later in your program without reassigning it."""


# Before clear Operation
colors = {"red", "green", "blue"}
print(f"Before .clear(): {colors}")

# After clear operation
colors.clear()
print(f"After .clear(): {colors}")