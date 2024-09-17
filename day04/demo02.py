
def function1(arg):
    print("arg =", arg)
    print("type of arg =", type(arg))
    print("addr of arg =", id(arg))


def print_line():
    print("-" * 40)


function1(123)
print_line()
function1(9.81)
print_line()
function1("Nilesh")
print_line()
function1(True)
print_line()
