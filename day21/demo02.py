# Descriptors
#   getter/setter
#   reusable
#   __get__(), __set__(), __delete__()
class MyDescriptor:
    def __init__(self, attr):
        self.__attr = attr

    def __get__(self, instance, owner):
        print(f"Getting: {self.__attr}")
        return instance.__dict__[self.__attr]

    def __set__(self, instance, value):
        print(f"Setting: {self.__attr}")
        instance.__dict__[self.__attr] = value

    def __delete__(self, instance):
        print(f"Deleting: {self.__attr}")
        del instance.__dict__[self.__attr]


class Person:
    name = MyDescriptor("name")
    age = MyDescriptor("age")


p1 = Person()
print("p1 dict :", p1.__dict__)
p1.name = "James Bond" # __set__()
p1.age = 65 # __set__()
print("p1 dict :", p1.__dict__)
print("name :", p1.name) # __get__()
print("age :", p1.age) # __get__()
del p1.age # __delete__()



