
def add(a: int, b: int):
    """
    add() is fn for addition of two numbers.

    :param a: first param int or float
    :param b: second param int or float
    :return: returns addition of two params
    """
    return a + b


def subtract(a, b):
    return a - b


x = 22
y = 7
z = add(x, y)
print("add result =", z)
print("add doc =", add.__doc__)
print("add name =", add.__name__)

print("print() doc =", print.__doc__)
print("input() doc =", input.__doc__)
