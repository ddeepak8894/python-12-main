
def function1():
    nums = [11, 22, 33, 44]
    print("traversing list using for loop")
    for n in nums:
        print("for loop :", n)

    print("traversing list using iterator")
    itr = iter(nums)
    print("itr :", next(itr))
    print("itr :", next(itr))
    print("itr :", next(itr))
    print("itr :", next(itr))
    print("itr :", next(itr)) # raise StopIteration error


# function1()


# iterator is not reusable -- once exhausted nothing fetched from same iterator
# you can create a new iterator (using iter()) and fetch all contents again.
def function2():
    nums = [11, 22, 33, 44]
    print("nums type :", type(nums)) # class list
    itr = iter(nums)
    print("itr type :", type(itr))  # class list_iterator
    print("itr 1st ele :", next(itr))   # 11
    print("itr 2nd ele :", next(itr))   # 22
    print("itr rest eles :", list(itr)) # list() init internally calls next() on itr and create list of eles
    print("another list from same itr :", list(itr)) # empty list []


# function2()


# each call to iter(nums) will create a new iterator
# and it can be processed independently.
def function3():
    nums = [11, 22, 33]
    itr1 = iter(nums)
    itr2 = iter(nums)
    print("itr1 elem :", next(itr1))    # 11
    print("itr1 elem :", next(itr1))    # 22
    print("itr1 elem :", next(itr1))    # 33
    print("itr2 elem :", next(itr2))    # 11
    print("itr2 elem :", next(itr2))    # 22
    print("itr2 elem :", next(itr2))    # 33


function3()



