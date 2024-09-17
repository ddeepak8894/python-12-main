
# Python variable scopes
#   global scope
#   local scope
#   nonlocal scope (will be discussed later)

# global var
num = 100


def func1():
    num = 200 # new local var (default behaviour -- global is not modified)
    print("in func1, num =", num) # 200


def func2():
    global num # tells python compiler to use global var (do not create new local var)
    num = 300 # modify global var
    print("in func2, num =", num) # 300


def func3():
    global name     # create a new var "name" with global scope
    name = "Sunbeam"
    print("in func3, name =", name)


func1()
print("out func, num =", num) # 100
func2()
print("out func, num =", num) # 300
func3()
print("out func, name =", name) # Sunbeam


