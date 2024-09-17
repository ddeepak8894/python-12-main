
# range() generates sequence of numbers
#   range(start, stop, step)
#       start is optional -- default start is 0 -- start is inclusive
#       stop -- stop is exclusive
#       step is optional -- default step is 1

def function1():
    r1 = range(0, 5)
    print("r1 :", r1)
    print("type of r1 :", type(r1))
    l1 = list(r1)
    print(l1)


# function1()


def function2():
    r2 = range(4) # default start=0
    print("r2 :", list(r2))


# function2()


def function3():
    r3 = range(1, 10, 2)
    print("r3 :", list(r3)) # [1, 3, 5, 7, 9]


# function3()


def function4():
    r4 = range(10, 1, -1)
    print("r4 :", list(r4)) # [10, 9, 8, 7, 6, 5, 4, 3, 2]


# function4()


def function5():
    for x in range(5): # 0, 1, 2, 3, 4
        print("range elem :", x)


# function5()


def function6():
    nums = [11, 22, 33, 44, 55]
    for i in range(len(nums)): # 0, 1, 2, 3, 4
        print("list elems: ", nums[i])


# function6()


def function7():
    r7 = range(1, 2, 0.1) # float type is not supported
    # r7 = range(1.1, 10.1, 1) # float type is not supported
    print("r7 =", list(r7))


function7()
