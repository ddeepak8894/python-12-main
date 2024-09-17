
def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


# condition will be true, when end user is running arithmetic module directly.
# condition will be false, when module is imported in another module.
if __name__ == '__main__':
    print("arithmetic -- module name =", __name__)
    num1 = 22
    num2 = 7
    print("addition =", add(22, 7))
