
# Empty function
def function1():
    pass


# Function call -- nothing will be done
# function1()


def outer_fn():
    # inner_fn() defined inside another fn = local fn or inner fn or nested fn
    # local vars and fns are not accessible outside fn
    def inner_fn():
        print("Inside, inner_fn()")

    inner_fn() # Can call inner fn from the enclosing fn.
    print("Inside, outer_fn()")


# outer_fn()
# inner_fn() # NameError: name 'inner_fn' is not defined.
# Local fns cannot be called from outside that (enclosing) fn


def outer2_fn():
    # Declaration of global variable (The function cannot be declared globally)
    global inner2_fn
    def inner2_fn():
        print("Inside, inner2_fn()")

    print("Inside, outer2_fn()")


# inner2_fn() # NameError: name 'inner2_fn' is not defined.

# global variable
number3 = 100


def outer3_fn():
    # local variable
    num3 = 200

    def inner3_fn():
        print("Inside, inner3_fn()")
        print("global number3 =", number3) # okay = 100
        print("outer3_fn local num3 =", num3) # okay = 200
        n3 = 300
        print("inner3_fn local n3 =", n3)  # okay = 300

    inner3_fn()
    print("Inside, outer3_fn()")
    # print("inner3_fn local n3 =", n3) # NameError: name 'n3' is not defined


# outer3_fn()


def outer4_fn():
    # local variable
    num4 = 200
    num5 = 600

    def inner4_fn():
        print("Inside, inner4_fn()")
        num4 = 400 # if assigned new value, then creates a new local variable
        nonlocal num5 # for inner fn this variable is non-local
        num5 = 800 # will modify local var of outer fn
        print("inner4_fn local num4 =", num4) # okay = 400
        print("outer4_fn local num5 =", num5)  # okay = 800

    inner4_fn()
    print("Inside, outer4_fn() -- num4 =", num4) # 200
    print("outer4_fn local num5 =", num5) # 800


outer4_fn()
# print("num5 =", num5) # NameError: name 'num5' is not defined

