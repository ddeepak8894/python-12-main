
print("demo02 -- module name =", __name__)


def function1():
    import arithmetic
    n1 = 22
    n2 = 7
    res = arithmetic.multiply(n1, n2)
    print("multiplication =", res)
    res = arithmetic.subtract(n1, n2)
    print("subtraction =", res)


# function1()


def function2():
    import arithmetic as ar
    n1 = 22
    n2 = 7
    res = ar.multiply(n1, n2)
    print("multiplication =", res)
    res = ar.subtract(n1, n2)
    print("subtraction =", res)


# function2()


def function3():
    from arithmetic import multiply, add
    # from arithmetic import *      # this statement is allowed outside the fn (on top)

    n1 = 22
    n2 = 7
    res = multiply(n1, n2)
    print(f"multiply({n1}, {n2}) = {res}")
    res = add(n1, n2)
    print(f"add({n1}, {n2}) = {res}")


# function3()


def function4():
    from arithmetic import multiply as mul
    from arithmetic import subtract as sub

    n1 = 22
    n2 = 7
    res = mul(n1, n2)
    print(f"mul({n1}, {n2}) = {res}")
    res = sub(n1, n2)
    print(f"sub({n1}, {n2}) = {res}")


function4()
