
# traversing list using enumerate()
# gives index as well as value at each position in list
def function1():
    names = ["Apple", "Mango", "Grapes", "Oranges"]
    en = enumerate(names)
    print("type of en :", type(en))
    print("en :", list(en)) # [(0, 'Apple'), (1, 'Mango'), (2, 'Grapes'), (3, 'Oranges')]
    for idx, val in enumerate(names):
        print(idx, " -- ", val)


# function1()


# repetition operator -- applicable for tuples as well as lists
def function2():
    tup = (10, 20)
    res1 = tup * 4
    print("res1 :", res1) # (10, 20, 10, 20, 10, 20, 10, 20)
    res2 = (tup,) * 4
    print("res2 :", res2) # ((10, 20), (10, 20), (10, 20), (10, 20))

    # list of 10 zeros
    list1 = [0] * 10
    print("list1 :", list1)
    # matrix of 3x4 -- all elements should be 1
    matrix = [ [1] * 4 ] * 3
    print("matrix :", matrix)


function2()

