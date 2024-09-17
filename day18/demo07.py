# list comprehension


# create list of squares of all numbers from 0 to 9.
# using loop
def function1():
    sqr_list = list()
    for n in range(10):
        sqr_list.append(n * n)
    return sqr_list


# print("sqr list: ", function1()) # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]


# create list of squares of all numbers from 0 to 9.
# using map
def function2():
    sqr_list = list(map(lambda n: n * n, range(10)))
    return sqr_list


# print("sqr list: ", function2()) # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]


# create list of squares of all numbers from 0 to 9.
# using list comprehension
def function3():
    sqr_list = [n * n for n in range(10)]
    return sqr_list


# print("sqr list: ", function3()) # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]


# create list of even number in range 0...10
def function4():
    even_nums = [n for n in range(10) if n % 2 == 0]
    return even_nums


# print("evens list: ", function4()) # [0, 2, 4, 6, 8]


def function5():
    pairs = [(x, y) for x in range(3) for y in range(3)]
    print(pairs)


# function5()


def function6():
    triplets = [(x, y, z) for x in range(1, 4) for y in range(1, 4) for z in range(1, 4) if x != y and y != z and x != z]
    print("type of triplets :", type(triplets))
    print(triplets)


# function6()


# set comprehension
def function7():
    nums = [1, 2, 3, 2, 1, 3, 4, 5, 2, 3, 4]
    sqr_list = {n * n for n in nums}    # set comprehension
    print(sqr_list)


# function7()


# dictionary comprehension
def function8():
    nums = [1, 2, 3, 4, 5]
    result = {n: n*n for n in nums}    # dictionary comprehension -- key:value
    print(result)


# function8()


def function9():
    people = [
        {"name": "James Bond", "age": 65, "addr": "London"},
        {"name": "Superman", "age": 60, "addr": "Crypton"},
        {"name": "Batman", "age": 45, "addr": "Gotham"}
    ]
    # get list of ages of all people whose age >= 60
    result = [p["age"] for p in people if p["age"] >= 60]
    for item in result:
        print(item)
    print()

    # get list of names & ages of all people whose age >= 60
    result = [(p["name"], p["age"]) for p in people if p["age"] >= 60]
    for item in result:
        print(item)
    print()


# function9()


def function10():
    map = {"k1": "v1", "k2": "v2", "k3": "v3", "k4": "v4"}
    values = [v.upper() for (k,v) in map.items()]
    print(values)


# function10()

