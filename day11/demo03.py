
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
    def __init__(self, name, age, roll, marks):
        Person.__init__(self, name, age) # call Parent class initializer
        self.__roll = roll
        self.__marks = marks

    def display_student(self):
        # self.display_person()
        Person.display_person(self)
        print(f"roll: {self.__roll}, marks: {self.__marks}")


s1 = Student("Soham", 12, 25, 85.6)
s1.display_student()

