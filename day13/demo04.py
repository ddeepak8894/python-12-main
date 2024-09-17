import math
import random as r


# math constants
def function1():
    print("PI =", math.pi)
    print("E =", math.e)


# function1()


def function2():
    res = math.factorial(5)
    print("factorial(5) =", res)
    res = math.fabs(-7.0)
    print("fabs(-7.0) =", res)
    res = math.sqrt(2)
    print("sqrt(2) =", res)
    res = math.cbrt(343)
    print("cbrt(343) =", res)
    res = math.gcd(12, 18)
    print("gcd(12, 18) =", res)


# function2()


def function3():
    num = r.random()
    print("random num betn 0 and 1 :", num)
    num = r.randint(10, 99)
    print("random int betn 10 and 99 :", num)
    nums = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    r.shuffle(nums)
    print("shuffled list :", nums)


function3()
