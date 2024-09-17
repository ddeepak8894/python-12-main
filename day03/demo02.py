
# input bill amount from user
# if bill amount is greater than 5000, give 10% discount
# print final bill

amount = float(input("Enter bill amount: "))
if amount > 5000.0:
    discount = amount * 0.10
    amount = amount - discount
print("Final Amount :", amount)

