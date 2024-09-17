
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def display(self):
        print(f"name: {self.__name}, age: {self.__age}")


class Student(Person):
    def __init__(self, name, age, roll, marks):
        # Person.__init__(self, name, age) # call Parent class initializer
        super().__init__(name, age)
        self.__roll = roll
        self.__marks = marks

    def get_roll(self):
        return self.__roll

    def display(self):
        # self.display() # RecursionError: maximum recursion depth exceeded
        # Person.display(self)
        super().display()
        print(f"roll: {self.__roll}, marks: {self.__marks}")


s1 = Student("Soham", 12, 25, 85.6)
print("s1 roll :", s1.get_roll())
print("s1 name :", s1.get_name())

p1 = Person("Sakshi", 12)
print("p1 name :", p1.get_name())
# print("p1 marks :", p1.get_marks())
# AttributeError: 'Person' object has no attribute 'get_marks'

# Polymorphism = Taking Many Forms
#   When same method is redefined in derived class -- Method overriding e.g. display()
#   When invoked, Python will call the method depending on type of object.
#   In Python, method calls are always dynamic i.e. runtime.
p1.display()    # calls Person.display()
s1.display()    # calls Student.display()
