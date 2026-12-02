"""Easy Question 2 — Combining Values with | (OR Patterns)
Write a function market_session(day: str) -> str 
using match (normalize input with .strip().lower() first):
"weekday" for "monday", "tuesday", "wednesday", "thursday", or "friday"
"weekend" for "saturday" or "sunday"
"invalid" for anything else"""



def market_session(day:str) -> str:
    day = day.strip().lower()
    match day:
        case "monday"|"tuesday"|"wednesday"|"thursday"|"friday":
            return "weekday"
        case "saturday"|"sunday":
            return "weekend"
        case _:
            return "invalid"


if __name__ == "__main__":
    day = input("Enter the day: ")
    print(market_session(day))

