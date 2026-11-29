"""Question 1: Basic Nesting (Gatekeeper)"""

age = input("Enter your Age: ")
Ticket = True

if age >= 18:
    if Ticket != False:
        print("Welcome in!")
    else:
        ("You need a ticket.")
else:
    ("Sorry, 18+ only")