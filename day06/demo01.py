
# Python lists

# Each function is this demo is independent demo.
# Focused to cover one concept at a time.


# demo of empty list
def function1():
    list1 = []
    list2 = list() # list() is conversion function
    print("type of list1 :", type(list1)) # <class 'list'>
    print("type of list2 :", type(list2)) # <class 'list'>


# function1()


# list of elements
def function2():
    nums = [11, 22, 33, 44, 55]
    print("type of nums :", type(nums))
    print("nums :", nums)
    print("length of nums :", len(nums)) # num of items = 5
    # list is indexable # 0-11, 1-22, 2-33, 3-44, 4-55
    # valid indexes: 0 to len-1
    print("nums[2] :", nums[2])
    # list is mutable # list elements can be modified/replaced
    nums[3] = 40
    print("nums :", nums)
    # accessing invalid index other than 0 to len-1 will cause runtime error
    print("nums[8] :", nums[8]) # IndexError: list index out of range


# function2()


# access elements one by one from list a.k.a. traversing
def function3():
    nums = [11, 22, 33, 44, 55]
    # while loop will run from 0 to 4 and nums[i] will access individual element
    i = 0
    while i < len(nums):
        print("nums[i] =", nums[i])
        i += 1
    # for loop access elements one by one from a collection
    for n in nums:
        print("list ele =", n)


# function3()


# +ve (fwd) and -ve (rev) indexing
def function4():
    nums = [11, 22, 33, 44, 55]
    print("first elem :", nums[0])
    print("second elem :", nums[1])
    print("third elem :", nums[2])
    print("fourth elem :", nums[3])
    print("fifth elem :", nums[4])

    print("last elem :", nums[-1])
    print("second last elem :", nums[-2])
    print("third last elem :", nums[-3])
    print("fourth last elem :", nums[-4])
    print("fifth last elem :", nums[-5])

    i = -1
    while i >= -len(nums):
        print("list elem rev order :", nums[i])
        i -= 1


# function4()


# list append() method add element at the end
def function5():
    nums = [10, 20, 30, 40, 50]
    print("nums =", nums) # 10, 20, 30, 40, 50
    nums.append(60)
    print("nums =", nums) # 10, 20, 30, 40, 50, 60
    nums.append(70)
    print("nums =", nums)  # 10, 20, 30, 40, 50, 60, 70
    print("length of nums =", len(nums)) # 7


# function5()


# list's insert() method can add element at given index
# if index is out of range, element will be added at respective end
def function6():
    nums = [10, 20, 30, 40, 50]
    print("nums =", nums) # 10, 20, 30, 40, 50
    nums.insert(2, 25)
    print("nums =", nums) # 10, 20, 25, 30, 40, 50
    nums.insert(0, 5)
    print("nums =", nums)  # 5, 10, 20, 25, 30, 40, 50
    nums.insert(9, 60) # if trying to insert at position >= len-1, it will be added at last index (like append)
    print("nums =", nums)  # 5, 10, 20, 25, 30, 40, 50, 60
    nums.insert(-1, 70) # same as nums.insert(7, 70)
    print("nums =", nums)   # 5, 10, 20, 25, 30, 40, 50, 70, 60
    nums.insert(-13, 80)
    print("nums =", nums)   # 80, 5, 10, 20, 25, 30, 40, 50, 70, 60


# function6()


# pop() deletes the last element from the list
def function7():
    nums = [10, 20, 30, 40, 50]
    x = nums.pop()
    print("elem deleted from end :", x) # 50
    y = nums.pop()
    print("elem deleted from end :", y) # 40


# function7()


# remove() method deletes given element if found
# otherwise ValueError is raised
def function8():
    nums = [10, 20, 30, 40, 50]
    print("nums =", nums)
    x = int(input("enter element to delete: "))
    nums.remove(x)
    print("nums =", nums)


# function8()


# list is ordered collection -- elems stored/retrieved in order of insertion
# in list duplicate element is allowed
# list.count() -- returns num of times given element is repeated.
#   returns 0 if element is not found in list
def function9():
    nums = [20, 70, 30, 10, 50, 30, 20, 30, 70]
    print("nums =", nums) # [20, 70, 30, 10, 50, 30, 20, 30, 70]
    n = int(input("Enter a number: "))
    cnt = nums.count(n)
    print(n, "repeated in list --", cnt, "times.")


# function9()


# "in" operator is used to check if given element is present in given collection
#   elem in collection
# if element is in collection, it gives True; otherwise False.
# the inverse condition can be checked using "not in" operator
#   elem not in collection
def function10():
    nums = [20, 70, 30, 10, 50, 30, 20, 30, 70]
    print("nums =", nums)  # [20, 70, 30, 10, 50, 30, 20, 30, 70]
    n = int(input("Enter a number: "))
    # if nums.count(n) > 0:
    #     print("element is found in list")
    # else:
    #     print("element is not found in list")
    if n in nums:
        print("element is found in list")
    else:
        print("element is not found in list")


# function10()


# deleting all occurrences of given element
def function11():
    nums = [20, 70, 30, 10, 50, 30, 20, 30, 70]
    print("nums =", nums)  # [20, 70, 30, 10, 50, 30, 20, 30, 70]
    n = int(input("Enter element to delete: "))
    cnt = nums.count(n)
    i = 1
    while i <= cnt:
        nums.remove(n)
        i += 1
    print("nums =", nums)


# function11()


# del operator can delete list element at given index
#   index can be +ve or -ve
#   if index is out of range, IndexError is raised
def function12():
    nums = [10, 20, 30, 40, 50]
    print("nums =", nums)   # 10, 20, 30, 40, 50
    idx = 4
    del nums[idx]
    print("after deleting at index", idx)
    print("nums =", nums)  # 10, 20, 30, 50


# function12()


# append() vs extend() vs += vs =
def function13():
    nums1 = [10, 20, 30, 40]
    print("nums1 =", nums1)
    nums1.append([50, 60]) # the list [50,60] added as one element in nums1 list
    print("after append() nums1 =", nums1)

    nums2 = [10, 20, 30, 40]
    print("nums2 =", nums2)
    nums2.extend([50, 60]) # elems from given list are added into nums2
    print("after extend() nums2 =", nums2)

    nums3 = [10, 20, 30, 40]
    print("nums3 =", nums3)
    nums3 += [50, 60] # elems from given list are added into nums3
    print("after += nums3 =", nums3)

    nums4 = [10, 20, 30, 40]
    print("nums4 =", nums4)
    nums5 = nums4 + [50, 60] # concat two lists and create a new list
    print("nums4 + [50, 60] = nums5 =", nums5)
    print("nums4 =", nums4)


# function13()


# list.reverse() will reverse the list
def function14():
    nums = [10, 20, 30, 40]
    print("nums =", nums)
    nums.reverse()
    print("after reverse()")
    print("nums =", nums)


# function14()

# list.sort() will sort elements in asc order (by default)
# use keyword param reverse=True to sort in reverse order
def function15():
    nums = [50, 20, 90, 30, 10, 40]
    print("nums =", nums)
    nums.sort()
    print("after sort()")
    print("nums =", nums) # 10, 20, 30, 40, 50, 90
    nums.sort(reverse=True)
    print("after sort() reverse")
    print("nums =", nums) # 90, 50, 40, 30, 20, 10


# function15()


# list can be created of any type
# list can also be of mixed types
def function16():
    list1 = [10, 20, 30, 40]
    for ele in list1:
        print("list1 ele ", ele, "of type", type(ele))
    print()
    list2 = [1.1, 2.2, 3.3, 4.4]
    for ele in list2:
        print("list2 ele ", ele, "of type", type(ele))
    print()
    list3 = ["s1", "s2", "s3", "s4"]
    for ele in list3:
        print("list3 ele ", ele, "of type", type(ele))
    print()
    list4 = [True, False, True, False]
    for ele in list4:
        print("list4 ele ", ele, "of type", type(ele))
    print()
    list5 = [10, 2.2, "s3", False]
    for ele in list5:
        print("list5 ele ", ele, "of type", type(ele))
    print()

    def add(x,y):
        print("add() :", x + y)

    def subtract(x,y):
        print("subtract() :", x - y)

    def multiply(x,y):
        print("multiply() :", x * y)

    def divide(x,y):
        print("divide() :", x / y)

    list6 = [add, subtract, multiply, divide]
    for ele in list6:
        print("list6 ele ", ele, "of type", type(ele))
        ele(22, 7)
    print()


# function16()


# list slicing:
#   list[start:end] -- start index included and end index is excluded
#       if end is not given, default end = len(list)
#       if start is not given, default start = 0
#   list[start:end:step] -- from start access element stepwise (end excluded)
#       step is optional and default is 1
def function17():
    nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("num of elems :", len(nums))
    print("nums[2:5] =", nums[2:5]) # 2, 3, 4
    print("nums[5:8] =", nums[5:8]) # 5, 6, 7
    print("nums[-5:-2] =", nums[-5:-2]) # 5, 6, 7
    print("nums[7:10] =", nums[7:10]) # 7, 8, 9
    print("nums[7:] =", nums[7:]) # 7, 8, 9
    print("nums[:3] =", nums[:3]) # 0, 1, 2
    print("nums[:] = ", nums[:]) # 0, 1, 2, 3, 4, 5, 6, 7, 8, 9

    nums1 = nums[:] # slicing always creates a copy of original list part
    nums1[0] = 11 # any changes in copy will not reflect in original list
    print("nums1 =", nums1)
    print("nums =", nums)

    nums2 = nums.copy() # copy() creates copy of original whole list
    nums2[0] = 111 # any changes in copy will not reflect in original list
    print("nums2 =", nums2)
    print("nums =", nums)

    # in slicing start must be less than end, otherwise empty list is returned
    print("nums[3:3] =", nums[3:3])
    print("nums[5:3] =", nums[5:3])

    # step=2 access alternate elements
    print("nums[0:10:2] =", nums[0:10:2]) # access elems from pos 0, 2, 4, 6, 8
    print("nums[1:10:2] =", nums[1:10:2])  # access elems from pos 1, 3, 5, 7, 9


function17()


# advanced slicing -- can be used to insert, update or delete slice from list
def function18():
    nums1 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    # update a slice of a list
    print("before update: nums1 =", nums1) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    nums1[3:6] = [30, 40, 50]
    print(" after update: nums1 =", nums1) # [0, 1, 2, 30, 40, 50, 6, 7, 8, 9]
    # insert a list into another list
    nums2 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("before insert: nums2 =", nums2) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    nums2[3:3] = [11, 22, 33]
    print(" after insert: nums2 =", nums2) # [0, 1, 2, 11, 22, 33, 3, 4, 5, 6, 7, 8, 9]
    # delete a slice of list
    nums3 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("before delete: nums3 =", nums3) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    nums3[3:6] = []
    print(" after delete: nums3 =", nums3) # [0, 1, 2, 6, 7, 8, 9]


# function18()
