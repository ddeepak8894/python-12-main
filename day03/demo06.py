
# input a month from user and print number of days in it
# using match-case statement (works with Python 3.10+)

m = int(input("Enter a month: "))

match m:
    case 1:
        print("Jan has 31 days")
    case 2:
        print("Feb has 28 or 29 days")
    case 3:
        print("Mar has 31 days")
    case 4 | 6 | 9 | 11:
        print("Month has 30 days")
    case x if 1 <= x <= 12:
        print("Month has 31 days")
    case _:   # default case is optional, but good practice to write it
        print("I don't know")
