"""Exercise 1: Basic Set Operations
Problem Statement: Write a Python program to create a set, add a new element to it, 
remove an element using remove(), and discard an element using discard().

Purpose: This exercise introduces you to the core mutation methods of Python sets. 
Understanding the difference between remove() and discard() is essential because one 
raises an error on missing elements while the other does not, making each suited to 
different real-world scenarios."""


fruits = {"apple", "banana", "cherry"}
fruits.add("Melon")
print(f"After add: {fruits}")

"""Removing the element with remove()"""
fruits.remove("apple")
print(f"After removing: {fruits}")

"""Removing with discard()"""
fruits.discard("apple")
print(f"After discarding: {fruits}")

