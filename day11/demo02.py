
# Single Inheritance
#   Single Derived class inherited from Single Base class.

# Base class, Super class, or Parent class
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def display_person(self):
        print(f"name: {self.__name}, age: {self.__age}")


# Student is a Person
# Derived class, Sub class, or Child class
class Student(Person):
    pass


# For Student class, Person __init__() and display_person() method is reused.
s1 = Student("Soham", 12)
s1.display_person()

