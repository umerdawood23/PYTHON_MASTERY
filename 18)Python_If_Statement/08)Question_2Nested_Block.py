"""Question 2: Adding an elif Inside a Nested Block (Movie Pricing)
Ask for day (e.g., "weekday" or "weekend") and is_student (True or False).
If day == "weekend":
If is_student: ticket price is $12.
Else: ticket price is $18.
Else if day == "weekday":
If is_student: ticket price is $8.
Else: ticket price is $12.
Else: print "Invalid day."
Print the final ticket price when valid."""

day = input("Enter the Day: ")
weekday = ("Monday", "Tuesday", "Wednesday", "Friday")
weekend = ("Saturday", "Sunday")
is_student = True

if day == weekday:
    if is_student != False:
        print("ticket price is $12.")
    else:
        print("ticket price is $18.")
elif day == weekend:
    if is_student != False:
        print("Ticket price is $8.")
    else:
        print("Ticket price is $12.")

