
# if two string literals are same, they are stored in same location
# no separate memory allocated for them
def function1():
    s1 = "SUNBEAM"
    s2 = "SUNBEAM"
    print(s1, "at addr", id(s1))
    print(s2, "at addr", id(s2))


# function1()


# strings can be concatenated like tuples using + operator or += operator
# in both cases, new string will be created
def function2():
    s1 = "Sunbeam"
    s2 = "Infotech"
    s3 = s1 + s2
    print("s1 =", s1) # "Sunbeam"
    print("s2 =", s2) # "Infotech"
    print("s3 =", s3) # "SunbeamInfotech

    s4 = "James"
    s5 = "Bond"
    s4 += s5
    print("s5 =", s5) # "Bond"
    print("s4 =", s4) # "JamesBond"


# function2()


def function3():
    s1 = "     Sunbeam   "
    print("s1 =|", s1, "| of length =", len(s1)) # 15
    s2 = s1.lstrip()
    print("s2 =|", s2, "| of length =", len(s2))  # 10
    s3 = s1.rstrip()
    print("s3 =|", s3, "| of length =", len(s3))  # 12
    s4 = s1.strip()
    print("s4 =|", s4, "| of length =", len(s4))  # 7

    st1 = "*****Python***"
    print("st1 =", st1)
    st2 = st1.strip("*")
    print("st2 =", st2)


# function3()


def function4():
    s1 = "6"
    print(s1, " --> isdigit() =", s1.isdigit()) # True
    s2 = "Nilesh"
    print(s2, " --> isalpha() =", s2.isalpha())  # True
    s3 = "SUNBEAM"
    print(s3, " --> isupper() =", s3.isupper())  # True
    s4 = "python"
    print(s4, " --> islower() =", s4.islower())  # True


# function4()


def function5():
    s1 = "this is an example string"
    parts = s1.split() # by default separator is white space
    print("s1 =", s1);
    print("parts =", parts)
    parts = s1.split(maxsplit=3)
    print("max 4 parts =", parts)

    s2 = "this,is,an,example,string"
    parts = s2.split(sep=",") # separator is given separator
    print("s2 =", s2);
    print("parts =", parts)

    parts = ['this', 'is', 'an', 'example', 'string']
    text = "$".join(parts)
    print("text =", text)


# function5()


def function6():
    people = [
        {"name": "James Bond", "age": 65, "addr": "London"},
        {"name": "Superman", "age": 60, "addr": "Crypton"},
        {"name": "Batman", "age": 45, "addr": "Gotham"}
    ]
    for p in people:
        # print(p['name'], p['age'], p['addr'])
        # s = str.format("|{:<15}|{:^8}|{:>10}|", p['name'], p['age'], p['addr'])
        s = f"|{p['name']:<15}|{p['age']:^8}|{p['addr']:>10}|" # same as str.format()
        print(s)


# function6()


def function7():
    length = 22
    breadth = 7
    area = length * breadth
    print(f"len:{length} * br:{breadth} = {area}")


function7()
