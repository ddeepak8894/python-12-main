
# Multi-level Inheritance
#   Person <-- Employee <-- Manager

# Hybrid Inheritance
#   Combination of multiple types of Inheritance

# Base class, Super class, or Parent class
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def display_person(self):
        print(f"name: {self.__name}, age: {self.__age}")


# Student is a Person
class Student(Person):
    def __init__(self, name, age, roll, marks):
        Person.__init__(self, name, age) # call Parent class initializer
        self.__roll = roll
        self.__marks = marks

    def display_student(self):
        # self.display_person()
        Person.display_person(self)
        print(f"roll: {self.__roll}, marks: {self.__marks}")


# Employee is a Person
class Emp(Person):
    def __init__(self, name, age, id, sal):
        Person.__init__(self, name, age)
        self.__id = id
        self.__sal = sal

    def display_emp(self):
        Person.display_person(self)
        print(f"id: {self.__id}, sal: {self.__sal}")


# Manager is a Employee
class Manager(Emp):
    def __init__(self, name, age, id, sal, team, bonus):
        Emp.__init__(self, name, age, id, sal)
        self.__team = team
        self.__bonus = bonus

    def display_manager(self):
        # self.display_emp()
        Emp.display_emp(self)
        print(f"team size: {self.__team}, bonus: {self.__bonus}")


s1 = Student("Soham", 12, 25, 85.6)
s1.display_student()

e1 = Emp("Sameer", 40, 5, 60000.0)
e1.display_emp()

m1 = Manager("Rahul", 42, 2, 80000.0, 8, 8000.0)
m1.display_manager()
