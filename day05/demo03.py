
def add(a, b):
    res = a + b
    print("In add() :", a, "+", b, "=", res)


def subtract(a, b):
    res = a - b
    print("In subtract() :", a, "-", b, "=", res)


def multiply(a, b):
    res = a * b
    print("In multiply() :", a, "*", b, "=", res)


def calculate(x, y, op):
    print("In calculate() -- ")
    op(x, y)


n1 = 22
n2 = 7
calculate(n1, n2, add)
calculate(n1, n2, subtract)
calculate(n1, n2, multiply)
print()

ops = [ add, subtract, multiply ]
for op in ops:
    op(22, 7)
