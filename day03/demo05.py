
# input a month from user and print number of days in it
m = int(input("Enter a month: "))

if m == 1:
    print("Jan has 31 days")
elif m == 2:
    print("Feb has 28 or 29 days")
elif m == 3:
    print("Mar has 31 days")
elif m == 4 or m == 6 or m == 9 or m == 11:
    print("Month has 30 days")
elif 1 <= m <= 12:
    print("Month has 31 days")
else:
    print("Invalid Month")
