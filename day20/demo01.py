

def calc():
    z = 10
    w = 1

    def add(x, y):
        return x + y + z + w

    return add


calc_add = calc()
res = calc_add(22, 7)
print(f"result: {res}")
print("calc_add type :", type(calc_add))
print("calc_add name :", calc_add.__name__)
print("captured vars :", calc_add.__closure__) # (<cell at 0x000002414C322620: int object at 0x00007FFC413BF9B8>, <cell at 0x000002414C322650: int object at 0x00007FFC413BFAD8>)
print("calc_add fn :", calc_add.__str__) # <method-wrapper '__str__' of function object at 0x000002414C344C20>

