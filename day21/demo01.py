# Python Properties

class Person:
    def __init__(self):
        self.__name = ''
        self.__age = 0

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if 0 <= age <= 100:
            self.__age = age
        else:
            raise ValueError(f"invalid age {age}")

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        if name and len(name) > 0:
            self.__name = name
        else:
            raise ValueError(f"name cannot be empty")


p1 = Person()
p1.name = "James Bond"
p1.age = 65
print("name :", p1.name)
print("age :", p1.age)



