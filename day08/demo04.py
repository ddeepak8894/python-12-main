
# variable argument length function -- all positional args
def function1(*args):
    print("type of args :", type(args), "of length :", len(args))
    print("args :", args) # access indiv elems using [i] or for loop


# function1(11, 22)
# function1("s1", "s2", "s3")
# function1(1.1, 2.2, 3.3, 4.4, 5.5)


def function2(**kwargs):
    print("type of args :", type(kwargs), "of length :", len(kwargs))
    print("args :", kwargs) # access indiv elems using [i] or for loop


# function2(n1=11, n2=22)
# function2(name1="s1", name2="s2", name3="s3")
# function2(num1=1.1, num2=2.2, num3=3.3, num4=4.4, num5=5.5)


def function3(*args, **kwargs):
    print("args =", args)
    print("kwargs =", kwargs)
    print()


function3(11, 22, 33, 44) # pos args collected in *args
function3(11, 22, 33, 44) # pos args collected in *args
function3(s1="str1", s2="str2", s3="str3") # kw args collected in **kwargs
function3(1.1, 2.2, num1=3.3, num3=4.4)
function3(11, 22, list1=[33, 44], set1={55, 66})