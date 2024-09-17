

# "add" is fn alias for the lambda fn
add = lambda a, b: print("In add() :", a, "+", b, "=", a + b)

# "subtract" is fn alias for the lambda fn
subtract = lambda a, b: print("In multiply() :", a, "-", b, "=", a - b)

# "mutliply" is fn alias for the lambda fn
multiply = lambda a, b: print("In multiply() :", a, "*", b, "=", a * b)


# User-defined -- Higher order function
def calculate(x, y, op):
    print("In calculate() -- ")
    op(x, y)


print("type of add =", type(add))
print("name of add =", add.__name__)
print("type of subtract =", type(subtract))
print("name of subtract =", subtract.__name__)
print("type of multiply =", type(multiply))
print("name of multiply =", multiply.__name__)

add(22, 7)
subtract(22, 7)
multiply(22, 7)

calculate(20, 15, add)
calculate(20, 15, subtract)
calculate(20, 15, lambda a, b: print("divide() :", a / b))

# x ** y --> value will be returned implicitly
# no separate "return" keyword needed here
power = lambda x, y: x ** y
res = power(3, 2)
print("power result =", res)