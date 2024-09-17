
def function1():
    nums = [10, 20, 30, 40, 50]
    x, y, *z = nums
    print("x =", x) # 10
    print("y =", y) # 20
    print("z =", z) # [30, 40, 50]
    x, *y, z = nums
    print("x =", x) # 10
    print("y =", y) # [20, 30, 40]
    print("z =", z) # 50


# function1()


def function2(x, y, z):
    print("x =", x) # "Steve"
    print("y =", y) # "Elon"
    print("z =", z) # "Bill"


names = ["Steve", "Elon", "Bill"]
# function2(names[0], names[1], names[2])
# function2(*names)


def function3(x, y, z):
    print("x =", x) # 20
    print("y =", y) # 70
    print("z =", z) # 50


coords = {"x": 20, "y": 70, "z": 50}
# function3(x=coords["x"], y=coords["y"], z=coords["z"])
function3(**coords) # to pass multiple kw args to the func
