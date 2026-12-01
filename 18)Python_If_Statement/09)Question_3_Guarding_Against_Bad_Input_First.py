"""Question 3: Guarding Against Bad Input First (Loan Eligibility)
Ask for credit_score (an int) and annual_income (a float).
First, check if credit_score is valid (300 through 850 inclusive).
If not, print "Invalid credit score." and do not evaluate income.
If valid:
If credit_score is greater than or equal to 700:
If annual_income is greater than or equal to 50000: print "Approved: Prime rate".
Else: print "Approved: Standard rate".
Else (score is between 300 and 699):
If annual_income is greater than or equal to 80000: print "Approved: Secured loan".
Else: print "Denied"."""


YES_VALUES = {"yes", "y", "true", "t"}
NO_VALUES = {"no","n", "false", "f"}

def Loan_Eligibility(credit_score: int , annual_income: float) -> bool:
    try:
        while True:
            credit_score = int(input("Enter your credit score: "))
    except (KeyboardInterrupt, EOFError):
        print("\nInput interrupted. Exiting cleanly.")
        while True:
            annual_income = float(input("Enter the annual income: "))
    except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted. Exiting cleanly.")

    if credit_score >= 300 and credit_score <=850:
        if credit_score >=700:
            if annual_income >= 50000:
                print("Approved: Prime rate.")
            else:
                print("Approved: Standard rate")
    elif credit_score >= 300 and credit_score <= 699:
        if annual_income >= 80000:
            print("Approved: Secured loan")
    else:
        print("Denied")
        

def main() -> None:
    try:
        while True:
            loan = Loan_Eligibility()
            print(f"The person has been {loan} the loan.")
            print("please enter A to check the loan_eligibility again.")

            while True:
                again = input("Check another loan eligilibility? (y/n):").strip().lower()
                if again in YES_VALUES:
                    print()
                    break
                if again in NO_VALUES:
                    print("Goodbye!")
                print("Please enter 'y' or 'n'.")
    except (KeyboardInterrupt, EOFError):
        print("\nInput interrupted. Exiting cleanly.")

if __name__ == "__main__":
    main()


