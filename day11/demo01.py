
class Person:
    # initializer
    def __init__(self, name="", age=0):
        print("Person initializing...")
        self.__name = name
        self.__age = age

    # deinitializer
    def __del__(self):
        print("Person deinitializing...")

    # facilitator
    def display(self):
        print(f"name: {self.__name}, age: {self.__age}")

    # setter method
    def set_name(self, name):
        if len(name) > 0:
            self.__name = name
        else:
            print("name cannot be empty.")

    # setter method
    def set_age(self, age):
        # if condition is true, execution will continue further
        # otherwise application is terminated with AssertionError.
        assert 0 <= age <= 100, "age must be between 0 to 100."
        self.__age = age

    # getter method
    def get_name(self):
        return self.__name

    # getter method
    def get_age(self):
        return self.__age


p1 = Person("James Bond")
print("p1 attributes :", p1.__dict__)
# print("p1 name :", p1.__name) # AttributeError: 'Person' object has no attribute '__name'
print("p1 name :", getattr(p1, "_Person__name")) # not good practice to access private attributes
print("p1 name :", p1._Person__name) # not good practice to access private attributes

# p1.__age = -4 # such accidental mistakes can be avoided -- private not directlt accessible
p1.set_age(65)
p1.display()

print("p1 name :", p1.get_name())
print("p1 age :", p1.get_age())

p2 = Person("Superman", 60)
p2.display()
