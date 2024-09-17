
# Each class in Python, itself is object of "type" class.
# Since Python 3, each class is directly or indirectly inherited from pre-defined "object" class.
#   This "object" class provides basic functionalities like __str__(), ...

# MRO - Method Resolution Order
#   For each class Python establishes a Method Resolution Order.
#   When a method is called on object, Python resolve method call according to MRO.
#   ClassName.mro() return MRO list.


class SomeClass:
    pass


obj = SomeClass()
print(SomeClass.__dict__)
print("type of obj :", type(obj)) # class SomeClass
print("type of SomeClass :", type(SomeClass)) # class type
print("Name :", SomeClass.__name__) # SomeClass
print("Base Class :", SomeClass.__base__) # class object
print("SomeClass MRO :", SomeClass.mro()) # [SomeClass, object]

print("type of object :", type(object)) # class type

print("HELP of any class -- help(classname)")
help(object)


class Point(object):
    def __init__(self, x, y):
        self.__x = x
        self.__y = y

    # return readable representation of object data
    def __str__(self):
        return f"({self.__x}, {self.__y})"


p1 = Point(4, 7)
print("p1 =", p1) # internally calls p1.__str__()
p2 = Point(3, 9)
print(f"p2 = {p2}") # internally calls p2.__str__()

