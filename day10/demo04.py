
# standard practice to write a class outside function (i.e. global class)
class Person:
    """
    attributes:
        __name: str -- name of person (alphabetical)
        __age: int -- age of person (0 <= age <= 100)
        __addr: str -- addr if person (alphabetical city name)
    methods:
        __init__()
        display()
    """

    def __init__(self, name, age, addr):
        self.__name = name
        self.__age = age
        self.__addr = addr

    # facilitator method-1
    def display(self):
        print("name :", self.__name)
        print("age :", self.__age)
        print("addr :", self.__addr)

    # facilitator method-2
    # if person is eligible for voting, then display "eligible" message
    # else "not eligible" message
    def can_vote(self):
        if self.__age >= 18:
            print("person is eligible for voting")
        else:
            print("person is not eligible for voting")


p1 = Person("James Bond", 65, "London")
p1.display()
p1.can_vote()
print("-" * 40)
p2 = Person("Superman", 12, "Crypton")
# p2.age = -4 # wrong value can be set (possible, because attributes are directly accessible -- public)
# p2.__age = -4 # private attr __age is not accessible outside -- here it can create a new attribute
p2.display()
p2.can_vote()
