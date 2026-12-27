"""Exercise 22: Count Unique Words
Practice Problem: Write a Python program to process a string and find the total number of unique words it contains, ignoring case differences.
Help: Python String Methods
Exercise Purpose: Practice combining lower(), split(), and set(), so you can measure vocabulary size or find distinct entries in text.

Given Input: text = "the cat sat on the mat the cat"
Expected Output: Unique word count: 5"""

text = "the cat sat on the mat the cat"

Unique_word_count = text.lower().split()
Unique_word_count = set(Unique_word_count)
Count = len(Unique_word_count)

print("Unique word count: ",Unique_word_count)
print("Unique word count: ",Count)

