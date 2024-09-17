# Descriptor
#   data desc: get and set/delete
#   non-data desc: get


class MyDescriptor:
    def __init__(self, attr, type, validate=None):
        self.__attr = attr
        self.__type = type
        self.__validate = validate

    def __get__(self, instance, owner):
        print(f"Getting: {self.__attr}")
        return instance.__dict__[self.__attr]

    def __set__(self, instance, value):
        print(f"Setting: {self.__attr}")
        if not isinstance(value, self.__type):
            raise ValueError(f"{self.__attr} attr type mismatch")
        if not self.__validate(value):
            raise ValueError(f"unexpected value for {self.__attr}")
        instance.__dict__[self.__attr] = value

    def __delete__(self, instance):
        print(f"Deleting: {self.__attr}")
        del instance.__dict__[self.__attr]


class Person:
    name = MyDescriptor("name", str, lambda s: len(s) > 0)
    age = MyDescriptor("age", int, lambda a: 0 <= a <= 100)


class Rectangle:
    length = MyDescriptor("length", float, lambda x: x >= 0)
    breadth = MyDescriptor("breadth", float, lambda x: x >= 0)

    def __init__(self, length=0, breadth=0):
        self.length = length
        self.breadth = breadth

    def calc_area(self):
        return self.length * self.breadth


p1 = Person()
print("p1 dict :", p1.__dict__)
p1.name = "James Bond" # __set__()
p1.age = 65 # __set__()
print("p1 dict :", p1.__dict__)
print("name :", p1.name) # __get__()
print("age :", p1.age) # __get__()
del p1.age # __delete__()

r1 = Rectangle(7.0, -5.0)
print(f"r1 area :", r1.calc_area())


