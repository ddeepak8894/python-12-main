
def function1():
    print("Inside, function1()...")


# Function Alias
function2 = function1
function1()
function2()

print("type of function1 :", type(function1))
print("type of function2 :", type(function2))
print("addr of function1 :", id(function1))
print("addr of function2 :", id(function2))
print("name of function1 :", function1.__name__)
print("name of function2 :", function2.__name__)
