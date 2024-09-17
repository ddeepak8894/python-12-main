
# Tuples = Immutable collection
#   Ordered collection
#   Indexed collection -- tup[i]


# Empty tuple
def function1():
    t1 = ( )
    print("t1 =", t1)
    print("type of t1 =", type(t1))
    t2 = tuple()
    print("t2 =", t2)
    print("type of t2 =", type(t2))
    print("len of t2 =", len(t2))


# function1()


# create tuple of single element
def function2():
    var1 = 10
    print("var1 is", var1, " of type", type(var1)) # int
    var2 = [10]
    print("var2 is", var2, " of type", type(var2)) # list
    var3 = (10) # by default () is in math expr
    print("var3 is", var3, " of type", type(var3)) # int
    var4 = (10,) # here ( ,)  -- tuple
    print("var4 is", var4, " of type", type(var4)) # tuple
    var5 = tuple([10])
    print("var5 is", var5, " of type", type(var5)) # tuple


# function2()


# duplicate elements allowed in tuple (just like list)
# tuple elements can be of same type or different types (just like list)
def function3():
    tup1 = (11, 22, 33, 22, 44, 33)
    print("tup1 :", tup1)
    tup2 = (2.2, 5.5, 7.7, 3.3)
    print("tup2 :", tup2)
    tup3 = ("Superman", "Spiderman", "Ironman", "Heman")
    print("tup3 :", tup3)
    tup4 = ("James Bond", 65, True, 76.8)
    print("tup4 :", tup4)


# function3()


def function4():
    tup = (11, 22, 33, 44, 55)
    # traverse tuple using for loop
    for x in tup:
        print("tup elem :", x)
    # traverse tuple using index based for loop
    # tuple indexing is same as list indexing (+ve as well as -ve)
    for i in range(len(tup)):
        print(i, "th elem of tup :", tup[i])


# function4()


# count(), index() and membership operators are same as list
def function5():
    tup = (11, 22, 11, 33, 22, 44, 66, 55, 22)
    n = 20

    cnt = tup.count(n)
    print(n, "repeated", cnt, "times in tup.")

    if n in tup:
        print(n, "is in tup")
    else:
        print(n, "is not in tup")

    idx = tup.index(n)
    print(n, "found at index", idx, "in tup.")


# function5()


# += concatenate tuple into a "new" tuple.
def function6():
    tup1 = (10, 20, 30, 40)
    print("tup1 =", tup1, "at addr ", id(tup1))
    tup1 += (50, 60)
    print("tup1 =", tup1, "at addr ", id(tup1))

    # tuple addition is same as list
    # creates a new tuple
    tup2 = (10, 20, 30, 40)
    tup3 = tup2 + (50, 60)
    print("tup3 =", tup3, "at addr ", id(tup3))


# function6()


# using ( ) on RHS to make a tuple is optional except for tuple of single elem
# both tup1 and tup2 are tuples
# if two tuples are exactly same, they are stored in same location.
#  no separate memory is allocated.
def function7():
    tup1 = (11, 22, 33)
    tup2 = 11, 22, 33
    print("tup1 =", tup1, "of type", type(tup1), "at addr", id(tup1))
    print("tup2 =", tup2, "of type", type(tup2), "at addr", id(tup2))


# function7()


def function8():
    # Tuple Packing
    person = ("James Bond", 65, "London")
    print("Name :", person[0])
    print("Age :", person[1])
    print("Addr :", person[2])

    # Tuple Unpacking
    # LHS is group of 3 variables
    # all three initialized in a single statement with 3 values in the tuple on RHS
    (name, age, addr) = person
    print("Name :", name)
    print("Age :", age)
    print("Addr :", addr)

    # ( ) on LHS for group of vars is optional.
    name, age, addr = person
    print("Name :", name)
    print("Age :", age)
    print("Addr :", addr)


# function8()


# swap two variables
def function9():
    x, y = 11, 22
    print("before swap: x =", x, "| y =", y)
    y, x = x, y
    print(" after swap: x =", x, "| y =", y)


# function9()


def function10():
    # tuple packing -- eid, name, job, sal, gender, dept
    emp = (1, "JOHN", "MGR", 1202.3, True, 20)
    # unpack tuple and print value
    eid, name, job, sal, gender, dept = emp
    print("eid =", eid)
    print("name =", name)
    print("job =", job)
    print("sal =", sal)
    print("gender =", gender)
    print("dept =", dept)
    print()
    # unpack tuple and but discard few elems in tuple
    eid, _, job, _, gender, _  = emp
    print("eid =", eid)
    print("job =", job)
    print("gender =", gender)
    print()
    # unpack tuple and but discard "last" 3 elems
    # here first 3 values unpacked and rest all are discarded
    eid, name, job, *_ = emp
    print("eid =", eid)
    print("name =", name)
    print("job =", job)
    print()

    # unpack tuple and but discard "staring" 3 elems
    *_, sal, gender, dept = emp
    print("sal =", sal)
    print("gender =", gender)
    print("dept =", dept)
    print()

    # unpack tuple and get only first and last elem -- discard rest all
    eid, *_, dept = emp
    print("eid =", eid)
    print("dept =", dept)
    print()

    # unpack tuple and get only first and last two elem and discard rest
    eid, name, *_, gender, dept = emp


# function10()

# list unpacking is also possible like tuples
def function11():
    emp = [1, "JOHN", "MGR", 1202.3, True, 20]

    eid, name, job, sal, gender, dept = emp
    print("eid =", eid)
    print("name =", name)
    print("job =", job)
    print("sal =", sal)
    print("gender =", gender)
    print("dept =", dept)
    print()


    eid, *_, dept = emp
    print("eid =", eid)
    print("dept =", dept)
    print()


function11()

