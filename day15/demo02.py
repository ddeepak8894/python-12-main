import numpy as np
import pandas as pd


def function1():
    s1 = pd.Series([10, 20, 30, 40, 50])
    print(s1)
    print("type of s1 :", type(s1)) # class 'pandas.core.series.Series'
    print("num of items :", s1.size) # 5
    print("dtype of items :", s1.dtype) # int64
    print("total data size :", s1.nbytes) # 40
    print("dim :", s1.ndim) # 1
    print("shape :", s1.shape) # (5,)
    print("keys :", s1.keys()) # RangeIndex(start=0, stop=5, step=1)
    print("values :", s1.values) # [10 20 30 40 50]
    print("type of values :", type(s1.values)) # class 'numpy.ndarray'


# function1()


def function2():
    # Series from list
    s1 = pd.Series([11, 22, 33, 44], dtype=np.int8)
    print(s1)
    # Series from tuple
    s2 = pd.Series((1.1, 2.2, 3.3, 4.4), dtype=np.float32)
    print(s2)
    # Series from set -- Error: TypeError: 'set' type is unordered
    # s3 = pd.Series({True, False, True, False})
    # Series from dict
    s4 = pd.Series({
        "name": "James Bond",
        "age": 65,
        "addr": "London",
        "gender": True
    })
    print(s4)
    print(s4.keys())
    print(s4.values)


# function2()


def function3():
    students = ["s1", "s2", "s3", "s4", "s5"]
    marks = [66, 88, 55, 66, 88]

    stud_mark_series = pd.Series(data=marks, index=students)
    print(stud_mark_series)
    print("marks of s4 :", stud_mark_series["s4"]) # 66
    # traverse over series values
    print("traversing the values in series: ")
    for value in stud_mark_series:
        print(value, end=", ")
    print()
    # traverse with key-values
    print("traversing the key-values in series: ")
    for key in stud_mark_series.keys():
        print(key, " --> ", value)


# function3()


def function4():
    students = ["s1", "s2", "s3", "s4", "s5"]
    marks = [66, 88, 55, 66, 88]

    mark_stud_series = pd.Series(data=students, index=marks)
    print(mark_stud_series)

    print("print students with marks=88")
    print(mark_stud_series[88])


function4()
