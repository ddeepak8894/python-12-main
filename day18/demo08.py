
# generator using comprehension syntax
nums = [1, 2, 3]
sqrs = (n * n for n in nums)
print("type of sqrs :", type(sqrs))
print("use the generator :")
for val in sqrs:
    print(val)
print("use the generator again :")
print("list -- ", list(sqrs))

list()