
# operator overloading

class Distance:
    def __init__(self, f=0, i=0):
        self.__feet = f
        self.__inches = i

    def __str__(self):
        return f"{self.__feet}' {self.__inches}\""

    def __add__(self, other):
        f = self.__feet + other.__feet
        i = self.__inches + other.__inches
        f = f + i // 12
        i = i % 12
        res = Distance(f, i)
        return res

    def __gt__(self, other):
        if self.__feet > other.__feet:
            return True
        if self.__feet == other.__feet and self.__inches > other.__inches:
            return True
        return False


d1 = Distance(4, 10)
d2 = Distance(2, 5)
d3 = d1 + d2
# By default, TypeError: unsupported operand type(s) for +: 'Distance' and 'Distance'
# However it is possible after implementing dunder __add__()
print(f"d1 = {d1}")
print(f"d2 = {d2}")
print(f"d3 = {d3}")

# By default, TypeError: '>' not supported between instances of 'Distance' and 'Distance'
# However it is possible after implementing dunder __gt__()
if d1 > d2:
    print("d1 is greater than d2")
else:
    print("d1 is not greater than d2")

