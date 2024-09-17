
# find minimum of two numbers
num1 = float(input("Enter num1: "))
num2 = float(input("Enter num2: "))

# if num1 < num2:
#     print("Min num1 =", num1)
# else:
#     print("Min num2 =", num2)

# shorthand if-else
## syntax: statement1 if condition else statement2
##  if condition is true, statement1 is executed.
##  if condition is false, statement2 is executed.
print("Min num1 =", num1) if num1 < num2 else print("Min num2 =", num2)
