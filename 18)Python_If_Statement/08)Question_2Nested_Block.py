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

WEEKEND_DAYS = {"weekend", "saturday", "sunday"}
WEEKDAY_DAYS = {"weekday", "monday", "tuesday", "wednesday", "thursday", "friday"}
YES_VALUES = {"true", "t", "yes", "y", "1"}
NO_VALUES = {"false", "f", "no", "n", "0"}


def get_day() -> str:
    while True:
        day = input("Enter day ('weekday', 'weekend', or day name): ").strip().lower()
        if day in WEEKEND_DAYS:
            return "weekend"
        if day in WEEKDAY_DAYS:
            return "weekday"
        print("Invalid day. Please enter 'weekday', 'weekend', or a valid day name.")


def get_is_student() -> bool:
    while True:
        choice = input("Are you a student? (yes/no or true/false): ").strip().lower()
        if choice in YES_VALUES:
            return True
        if choice in NO_VALUES:
            return False
        print("Invalid input. Please enter 'yes'/'no' or 'true'/'false'.")


def calculate_price(day_type: str, is_student: bool) -> int:
    if day_type == "weekend":
        if is_student:
            return 12
        return 18

    # day_type is guaranteed to be "weekday" here
    if is_student:
        return 8
    return 12


def main() -> None:
    try:
        while True:
            day_type = get_day()
            is_student = get_is_student()
            price = calculate_price(day_type, is_student)
            print(f"Final ticket price: ${price}\n")

            while True:
                again = input("Check another ticket? (y/n): ").strip().lower()
                if again in YES_VALUES:
                    print()
                    break
                if again in NO_VALUES:
                    print("Goodbye!")
                    return
                print("Please enter 'y' or 'n'.")
    except (KeyboardInterrupt, EOFError):
        print("\nInput interrupted. Exiting cleanly.")


if __name__ == "__main__":
    main()