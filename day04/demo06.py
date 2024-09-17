# global variable = accessible inside funcs and outside funcs (in same file)
num = 100

def func1():
    print("in func1, num =", num)

def func2():
    name = "Nilesh" # local variable, accessible only in func in which it is declared
    print("in func2, name =", name)


print("outside func, num =", num)
func1()
func2()
# print("outside func, name =", name) # NameError: name 'name' is not defined

