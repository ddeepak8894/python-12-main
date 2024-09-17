
# input a number from user, and print if it is +ve or -ve
num = int(input("Enter a number: "))

# if num == 0:
#     print("Zero")
# else:
#     if num > 0:
#         print("+ve")
#     else:
#         print("-ve")

print("Zero") if num == 0 else print("+ve") if num > 0 else print("-ve")
