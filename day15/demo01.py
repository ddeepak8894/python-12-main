import numpy as np


def function1():
    arr = np.array([11, 22, 33, 44, 55, 66, 77, 88, 99])
    print("Even and Div By 3 Numbers: ", arr[(arr % 2 == 0) | (arr % 3 == 0)])
    print("type of arr :", type(arr)) # class 'numpy.ndarray'


function1()
