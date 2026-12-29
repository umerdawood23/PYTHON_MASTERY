"""Exercise 23: Convert Set to Joined String
Practice Problem: Write a Python program to convert a set of words into a single string where each element is separated by a specified delimiter.

Exercise Purpose: Learn to turn a set into text with sorted() and join(), so your output has the same order every time.

Given Input: tags = {"python", "set", "programming", "tutorial"}

Expected Output:"""


tags = {"python", "set", "programming", "tutorial"}

results = " | ".join(sorted(tags))

print(results)