#The user enters a year and a month number. 
# Print how many days that month has. 
# February depends on leap years: divisible by 4, 
# except century years unless they are divisible by 400. 
# Test February for 1900, 2000, 2024 and 2026.

def days_in_a_month(year,month):
    if month in [1,3,5,7,8,10,12]:
        return 31
    elif month in [4,6,9,11]:
        return 30
    elif month ==2:
        if(year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
            return 29
        else:
            return 28


year = int(input("Enter a year: "))
month = int(input("Enter a month number (1-12): "))
print(f"The number of days in month {month} of year {year} is: {days_in_a_month(year,month)}")