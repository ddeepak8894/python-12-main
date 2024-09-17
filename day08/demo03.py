
# Dictionary a.k.a. Hash tables in Data structures, Maps in Java
#   Collection that stores data in key-value pair.
#   Fast searching (by key)
# Syntax: { k1: v1, k2: v2, k3: v3, k4: v4 }
#   Key is any single value (String, Int, ...) -- Cannot be duplicated.
#   Value can be any single value or a collection of values -- Can be duplicated.

# empty dictionary
def function1():
    d1 = { }
    print("type of d1 :", type(d1))
    d2 = dict()
    print("type of d2 :", type(d2))


# function1()


# dictionary is ordered collection (since Python 3.7)
def function2():
    # If key is duplicated, then next value will replace the old value (for the key)
    map = {
        "name": "James Bond",
        "age": 65,
        "addr": "London",
        "age": 70,
        "full_name": "James Bond",
        "movies": ["Skyfall", "Casino Royale", "Spectre"]
    }
    print(map)


# function2()


# dictionary traversal
def function3():
    map = {"k1": "v1", "k2": "v2", "k3": "v3", "k4": "v4"}
    print("map =", map)
    print("map keys =", map.keys())
    for key in map.keys():
        print("key =", key)
    print("map values =", map.values())
    for value in map.values():
        print("value =", value)
    print("map keys-values =", map.items())
    for key, value in map.items():
        print(key, " -- ", value)


# function3()


# add/update in dictionary
def function4():
    map = {1: "One", 2: "Two", 3: "Three", 4: "Four"}
    print("map =", map)
    map[5] = "Five" # if key not found, new key-value will be added
    print("map =", map)
    map.update({6: "Six"}) # if key not found, new key-value will be added
    print("map =", map)
    map[5] = "FIVE" # if key found, new value will replace old value
    map.update({6: "SIX"})  # if key found, new value will replace old value
    print("map =", map)


# function4()


# delete from dictionary by key
def function5():
    map = {1: "One", 2: "Two", 3: "Three", 4: "Four"}
    print("map =", map)
    map.popitem() # deletes last key-value pair i.e. 4
    print("map =", map)
    key = 2
    map.pop(key) # deletes key-value with key=2
    print("map =", map)
    key = 1
    del map[key] # deletes key-value with key=1
    print("map =", map)


# function5()


# list of dictionaries
def function6():
    people = [
        {"name": "James Bond", "age": 65, "addr": "London"},
        {"name": "Superman", "age": 60, "addr": "Crypton"},
        {"name": "Batman", "age": 45, "addr": "Gotham"}
    ]
    for p in people:
        # print(p)
        print(p["name"], p["age"])


# function6()


# find by key in a dictionary
def function7():
    map = {"k1": "v1", "k2": "v2", "k3": "v3", "k4": "v4"}

    key = "k2" # can input from user
    value = map[key] # get value for the given key, if key is found; otherwise KeyError
    print("value for", key, "is", value)

    key = "k2"
    if key in map:
        value = map[key]
    else:
        value = None
    print("value for", key, "is", value)

    key = "k6"
    value = map.get(key) # get value for the given key, if key is found; otherwise return None
    print("value for", key, "is", value)

    value = map.get(key, "Unknown") # here 2nd arg is default value to return if key not found
    print("value for", key, "is", value) # get value for the given key, if key is found; otherwise return default


function7()
