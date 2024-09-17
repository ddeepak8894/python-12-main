
# set -- collection of unique elements (no duplicates allowed)
#   unordered collection -- order is not maintained (as per order of insertion)
#   un-indexed collection -- individual elem cannot be accessed using index "set[i]"
# syntax: {10, 20, 30, 40}

# empty set
def function1():
    s1 = {} # this is not a set -- it is dictionary
    print("type of s1 :", type(s1))
    s2 = set() # this is a set
    print("type of s2 :", type(s2))


# function1()


# set of multiple values
def function2():
    s1 = {10, 20, 30, 40, 30, 10, 20, 50, 30, 20, 40}
    print("s1 :", s1) # duplicates are skipped (not stored)
    # unordered collection -- elements are not in order of insertion
    print("len of s1 :", len(s1)) # 5

    s2 = set(["India", "Africa", "USA", "France", "India"])
    print("s2 :", s2)
    print("len of s2 :", len(s2)) # 4

    s3 = { 3.14, "One", 60 }
    print("s3 :", s3)


# function2()


# traverse set
def function3():
    s1 = {11, 22, 33, 44, 55}
    for x in s1:
        print("set elem :", x)


# function3()


# set is mutable -- add(), remove(), ...
def function4():
    s1 = {11, 22, 33, 44, 55}
    print("s1 :", s1)
    s1.add(66)
    print("after add 66 s1 :", s1)
    s1.remove(33)
    print("after remove 33 s1 :", s1)


# function4()


def function5():
    s1 = {10, 20, 30, 40}
    s2 = {30, 40, 50, 60}
    # set intersection -- common in s1 and s2
    res1 = s1.intersection(s2)
    print("intersection :", res1)
    res2 = s1 & s2
    print("intersection :", res2)
    # set union -- common in s1 and s2 + unique in s1 + unique in s2
    res1 = s1.union(s2)
    print("union :", res1)
    res2 = s1 | s2
    print("union :", res2)
    # set difference -- s1 - s2 -- unique in s1
    res1 = s1.difference(s2)
    print("s1 difference s2 :", res1)
    res2 = s1 - s2
    print("s1 - s2 :", res2)
    # set difference -- s2 - s1 -- unique in s2
    res1 = s2.difference(s1)
    print("s2 difference s1 :", res1)
    res2 = s2 - s1
    print("s2 - s1 :", res2)
    # set symmetric difference -- unique in s1 + unique in s2
    res1 = s1.symmetric_difference(s2)
    print("difference :", res1)
    res2 = s1 ^ s2
    print("s1 ^ s2 :", res2)


# function5()


# remove duplicates from list
def function6():
    nums = [10, 20, 30, 40, 50, 20, 30, 10, 50, 30, 20]
    unique_nums = set(nums)
    print("unique_nums :", unique_nums)


# function6()


def function7():
    fruits = { "Apple", "Mango", "Orange", "Banana", "Mango" }
    print("fruits :", fruits)

    imm_fruits = frozenset(fruits)
    print("immutable fruits :", imm_fruits)
    imm_fruits.add("Grapes") # AttributeError: 'frozenset' object has no attribute 'add'


function7()
