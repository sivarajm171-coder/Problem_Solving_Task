# Given an array of years, print all the years that are leap years. (5M) 
# A year is a leap year if it meets either of these conditions 
# Divisible by 400: Any year that can be divided evenly by 400 is a leap year (for example, 1600 and 2000).
# Divisible by 4 and not by 100: Any year that is divisible by 4, as long as it is not divisible by 100, is a leap year (for example, 2004 or 2024). [1, 2, 3]
# Quick Examples
# 2000: Leap year (divisible by 400)
# 2004: Leap year (divisible by 4, not by 100)
# 1900: Not a leap year (divisible by 100, but not by 400)
# 2023: Not a leap year (not divisible by 4)

years = [2000, 2004, 1900, 2023, 2024]

for year in years:
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print(year)