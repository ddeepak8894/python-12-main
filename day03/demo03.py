
# input age of a person
# print message if person can work or not.
# person can work only if his age is >= 18 and <= 60.

age = int(input("Enter age: "))
# if age >= 18 and age <= 60:
#     print("Person can work")
# else:
#     print("Person cannot work")

# In Python, range checking can be done by cascading comparison operators.
if 18 <= age <= 60:
    print("Person can work")
else:
    print("Person cannot work")
