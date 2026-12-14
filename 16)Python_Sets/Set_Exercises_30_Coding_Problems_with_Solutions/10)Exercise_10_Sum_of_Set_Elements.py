"""Exercise 10: Sum of Set Elements
Problem Statement: Write a Python program to calculate the total sum of all 
elements in a set manually using a loop, without using the built-in sum() function."""

numbers = {10, 20, 30, 40, 50}

sum = 0
for x in numbers:
    #sum = sum + x # Using the  Sum = Sum + x
    sum += x

print(f"Sum: {sum}")