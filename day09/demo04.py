
import collections


# namedtuple -- creates an immutable tuple in which each elem is associated with some name.
def function1():
    # "Const" represents a namedtuple type which have three attributes
    #   these attributes cannot be modified (immutable)
    Const = collections.namedtuple(typename="Const", field_names=["PI", "ZERO", "E"])
    # create object of Const type and assign const values
    c = Const(PI=3.1415, ZERO=0, E=2.71)
    print("type of c =", type(c)) # Const
    print("PI =", c.PI, " -- ", c[0])
    print("ZERO =", c.ZERO, " -- ", c[1])
    print("E =", c.E, " -- ", c[2])
    # c.PI = 3.42     # AttributeError: can't set attribute


# function1()


def function2():
    fruits = { "apple": 1, "mango": 2, "grapes": 3 }
    print("fruits =", fruits)
    # print("value for orange =", fruits["orange"]) # KeyError

    # defaultdict() is special type of dictonary in which, if key is not
    # found, automatically a new key-value pair is created and added in it.
    def_fruits = collections.defaultdict(int)
    def_fruits['apple'] = 1
    def_fruits['mango'] = 2
    def_fruits['grapes'] = 3
    print("def_fruits =", def_fruits)
    print("def_fruits['mango'] =", def_fruits['mango']) # 2
    print("def_fruits['orange'] =", def_fruits['orange']) # 0
    print("def_fruits =", def_fruits)


# function2()


# find num of occurrences of each char in input string
def function3():
    text = "sunbeaminfotechnilesh"
    charcnt1 = dict()
    for ch in text:
        cnt = charcnt1.get(ch, 0)
        charcnt1[ch] = cnt + 1
    print(charcnt1)

    text = "sunbeaminfotechnilesh"
    charcnt2 = collections.defaultdict(int)
    for ch in text:
        # charcnt2[ch] = charcnt2[ch] + 1
        charcnt2[ch] += 1
    print(charcnt2)

    # Counter is a special dictionary used to count number of occurrences
    # of elements in a list.
    text = "sunbeaminfotechnilesh"
    charcnt3 = collections.Counter(text)
    print(charcnt3)


function3()
