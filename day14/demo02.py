
import numpy as np


def function1():
    a1 = np.array([1, 2, 3])
    a2 = np.array([3, 2, 1])
    # arithmetic operators
    res = a1 + a2
    print(f"{a1} + {a2} = {res}")
    res = a1 - a2
    print(f"{a1} - {a2} = {res}")
    res = a1 * a2
    print(f"{a1} * {a2} = {res}")
    res = a1 / a2
    print(f"{a1} / {a2} = {res}")
    res = a1 // a2
    print(f"{a1} // {a2} = {res}")
    res = a1 % a2
    print(f"{a1} % {a2} = {res}")
    res = a1 ** a2
    print(f"{a1} ** {a2} = {res}")
    # comparison operations
    res = a1 == a2
    print(f"{a1} == {a2} = {res}")


# function1()


# broadcast operations -- done with each elem of array
def function2():
    arr = np.array([1, 2, 3])
    res = arr + 10
    print(f"{arr} + 10 = {res}")
    res = arr - 10
    print(f"{arr} - 10 = {res}")
    res = arr * 10
    print(f"{arr} * 10 = {res}")
    res = arr / 10
    print(f"{arr} / 10 = {res}")
    res = arr ** 10
    print(f"{arr} ** 10 = {res}")

    res = arr <= 2
    print(f"{arr} <= 2 = {res}")
    res = arr != 2
    print(f"{arr} != 2 = {res}")


# function2()


def function3():
    arr = np.array([11, 22, 33, 44, 55])
    print("arr[1] =", arr[1]) # 22
    print("arr[-3] =", arr[-3])  # 33
    for i in range(arr.size):
        print(f"arr[{i}] = {arr[i]}")


# function3()


def function4():
    arr = np.array([11, 22, 33, 44, 55])
    print(f"arr[1:4] = {arr[1:4]}") # 22, 33, 44
    print(f"arr[:3] = {arr[:3]}") # 11, 22, 33
    print(f"arr[::-1] = {arr[::-1]}") # 55 44 33 22 11


# function4()


def function5():
    # int array indexing
    arr = np.array([11, 22, 33, 44, 55, 66, 77])
    indexes = [1, 2, 4, 6]
    print(f"arr[{indexes}] =", arr[indexes]) # [22 33 55 77]
    # bool array indexing
    selected = [True, False, True, False, False, True, False]
    print(f"arr[{selected}] =", arr[selected])  # [11 33 66]


# function5()


def function6():
    # numpy filtering
    arr = np.array([11, 22, 33, 44, 55, 66, 77, 88, 99])
    selected = arr % 2 == 0
    print("even selected :", selected)
    evens = arr[selected]
    print("even nums :", evens)
    odds = arr[arr % 2 != 0]
    print("odd nums :", odds)
    morethan50 = arr[arr > 50]
    print("> 50 :", morethan50)
    even_or_divby3 = arr[(arr % 2 == 0) | (arr % 3 == 0)]
    print("even or divisible by 3 :", even_or_divby3)


# function6()


def function7():
    # numpy searching
    arr = np.array([11, 22, 33, 44, 55, 66, 77, 88, 99])
    sel_indexes = np.where(arr > 50)
    print("arr > 50 -- indexes :", sel_indexes)
    res = arr[sel_indexes]
    print("arr > 50 -- elems :",res)


function7()
