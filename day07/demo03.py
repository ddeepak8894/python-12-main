
# Nested collections i.e. Collection of collection

# list of list -- 2-d list
def function1():
    nums = [
        [10, 20, 30],
        [40, 50, 60, 70],
        [80, 90]
    ]
    print("len of nums :", len(nums)) # 2
    print("nums :", nums) # [[10, 20, 30], [40, 50, 60]]
    print("nums[0] :", nums[0]) # [10, 20, 30] -- type list
    print("nums[1] :", nums[1])  # [40, 50, 60] -- type list
    for row in nums:
        print("row --", row)
    print("nums[1][2] :", nums[1][2]) # 60
    for i in range(len(nums)):
        for j in range(len(nums[i])):
            print("nums[i][j] =", nums[i][j])


# function1()


# tuple of tuple
def function2():
    nums = (
        (10, 20, 30),
        (40, 50, 60, 70),
        (80, 90)
    )
    # access is same as list of list
    print("nums =", nums)


# function2()


# list of tuple
def function3():
    people = [
        ("Bond", 65, "London"),
        ("Superman", 60, "Crypton"),
        ("Batman", 45, "Gotham")
    ]
    print("people =", people) # type -- class list
    print()
    # traverse list of tuples
    for p in people:
        print(p)
    print()
    # traverse list of tuples and unpack it
    for p in people:
        name, age, addr = p
        print("name =", name, "| age =", age, "| addr =", addr)
    print()
    # traverse list of tuples and unpack it
    for (name, age, addr) in people:
        print("name =", name, "| age =", age, "| addr =", addr)
    print()


# function3()


# list of tuples
def function4():
    people = [
        ("Bond", 65, "London"),
        ("Superman", 60, "Crypton"),
        ("Batman", 45, "Gotham")
    ]
    # people is a list and it is mutable (can add new tuple, can delete existing tuple or replace a tuple)
    # however cannot modify contents of a tuple (because tuples are immutable)
    people.append(("Ironman", 55, "USA"))
    print(people)

    people[0][1] = 66 # trying to modify tuple -- Error
    # TypeError: 'tuple' object does not support item assignment


# function4()


# tuple of lists
def function5():
    tup = (
        [10, 20, 30],
        [60, 70, 80]
    )
    print("tup =", tup)
    # traversing is similar to list of list

    # tuple cannot be modified i.e. in same tuple cannot add new list or delete existing list
    # tup[1] = [66, 77, 88] # TypeError: 'tuple' object does not support item assignment

    # but list in tuple can be modified.
    tup[0][1] = 22 # 20 replaced by 22
    print("tup =", tup)
    tup[1].append(90) # 90 is appended to list [60, 70, 80]
    print("tup =", tup)
    tup[0].extend([40, 50]) # 40, 50 is extended to list [10, 22, 30]
    # tup[0] += [40, 50] # TypeError: 'tuple' object does not support item assignment
    print("tup =", tup)


function5()
