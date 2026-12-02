"""Easy Question 3 — Guard Condition (if) on a Simple Match
Write a function risk_tier(drawdown_pct: float) -> str 
using match where drawdown_pct is a positive percentage 
(e.g., 12.5 means 12.5%):
"invalid" if drawdown_pct < 0
"low" if between 0 and 5 (inclusive)
"moderate" if greater than 5 and up to 15 (inclusive)
"high" if greater than 15"""

def risk_tier(drawdown_pct: float) -> str:
    match drawdown_pct:
        case x if x < 0:
            return "invalid"
        case x if x <=5:
            return "low"
        case x if x <= 15:
            return "moderate" 
        case _:
            return "high"



