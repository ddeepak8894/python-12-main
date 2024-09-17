
import numpy as np


def print_array_info(arr):
    print("arr =", arr)
    print("arr dtype =", arr.dtype)
    print("arr item size =", arr.itemsize)
    print("arr num of items =", arr.size)
    print("arr total size =", arr.nbytes)
    print("arr dimensions =", arr.ndim)
    print("arr shape =", arr.shape)
    print("arr flags =", arr.flags)
    print()


def function1():
    arr1 = np.array([11, 22, 33, 44, 55])
    print_array_info(arr1)
    arr2 = np.array([1.1, 2.2, 3.3, 4.4, 5.5])
    print_array_info(arr2)
    arr3 = np.array([True, False, True, False])
    print_array_info(arr3)
    arr4 = np.array(["ABCDEFG", "PQR", "XYZ"])
    print_array_info(arr4)
    arr5 = np.array([12, 3.14, True, "Nilesh"])
    print_array_info(arr5)


# function1()


def function2():
    arr1 = np.array([11, 22, 33, 44, 55])
    print_array_info(arr1) # dtype=int64
    arr2 = np.array([11, 22, 33, 44, 55], dtype=np.uint8)
    print_array_info(arr2) # dtype=uint8
    arr3 = np.array([1.1, 2.2, 3.3, 4.4, 5.5])
    print_array_info(arr3)  # dtype=float64
    arr4 = np.array([1.1, 2.2, 3.3, 4.4, 5.5], dtype=np.float16)
    print_array_info(arr4)  # dtype=float16
    arr5 = np.array([11, 2.2, True, "1234"], dtype=np.int16)
    print_array_info(arr5)  # dtype=int16
    # if "String" is not convertible to int type, then raise runtime error


# function2()


def function3():
    # create numpy array from list collection
    arr1 = np.array([11, 22, 33])
    print_array_info(arr1)
    # create numpy array from tuple collection
    arr2 = np.array((11, 22, 33))
    print_array_info(arr2)
    # create numpy array from list of list -- num of elems in sublist must be same
    arr3 = np.array([
        [10, 20, 30],
        [40, 50, 60]
    ])
    print_array_info(arr3)


# function3()


def function4():
    # array from range of elems
    arr1 = np.arange(1, 5)
    print_array_info(arr1)
    # array of all 1s
    arr2 = np.ones(5, dtype=np.int8)
    print_array_info(arr2)
    arr3 = np.ones((3,4), dtype=np.int8)
    print_array_info(arr3)
    # array of all 0s
    arr4 = np.zeros(4) # default dtype = float64
    print_array_info(arr4)
    arr5 = np.zeros((2,3), dtype=np.int16) # dtype = int16
    print_array_info(arr5)
    # array of random nums
    arr6 = np.random.randint(10, 100, size=5)
    print_array_info(arr6)


# function4()


def function5():
    arr1 = np.array([
        [10, 20, 30],
        [40, 50, 60]
    ])
    print_array_info(arr1) # 2x3 array
    arr2 = arr1.reshape((3, 2))
    print_array_info(arr2)
    arr3 = arr1.reshape((1, 6))
    print_array_info(arr3)
    arr4 = arr1.reshape((6, 1))
    print_array_info(arr4)
    arr5 = arr1.reshape((6,)) # tuple of one ele = shape -- 1d [6]
    print_array_info(arr5)
    print_array_info(arr1) # note that original arr1 is not modified
    # reshape() creates a new ndarray object


# function5()


def function6():
    arr1 = np.array([
        [10, 20, 30],
        [40, 50, 60]
    ])
    print_array_info(arr1) # 2x3 array
    arr2 = arr1.flatten()
    print_array_info(arr2)


# function6()


def function7():
    arr1 = np.array([11, 22, 33, 44])
    arr2 = arr1.copy()
    arr1[1] = 20
    arr1[3] = 40
    arr2[0] = 10
    arr2[2] = 30
    print_array_info(arr1)
    print_array_info(arr2)


# function7()


def function8():
    arr1 = np.array([11, 22, 33, 44])
    arr2 = arr1.view()
    arr1[1] = 20
    arr1[3] = 40
    arr2[0] = 10
    arr2[2] = 30
    print_array_info(arr1)
    print_array_info(arr2)


# function8()


def function9():
    arr1 = np.array([
        [10, 20, 30],
        [40, 50, 60]
    ])
    print_array_info(arr1) 
    arr1.resize([4, 2])
    print_array_info(arr1)
    arr1.resize([2, 2])
    print_array_info(arr1)


function9()