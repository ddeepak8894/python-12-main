
# in this demo we have created all classes in a function -- local class.
# however, standard practice is to create classes globally.
# see the next demo.

def function1():
    # empty class
    class Person:
        pass

    # p1 and p2 are objects of Person
    p1 = Person()
    p2 = Person()

    print("type of p1 :", type(p1))
    print("addr of p1 :", id(p1))
    print("type of p2 :", type(p2))
    print("addr of p2 :", id(p2))


# function1()


def function2():
    # empty class
    class Person:
        pass

    # p1 and p2 are objects of Person
    p1 = Person()
    setattr(p1, "name", "James Bond")
    setattr(p1, "age", 65)
    setattr(p1, "email", "james@bond.com")

    p2 = Person()
    setattr(p2, "name", "Superman")
    setattr(p2, "addr", "Crypton")
    setattr(p2, "mobile", "1234567890")

    print("type of p1 :", type(p1))
    print("addr of p1 :", id(p1))
    print("attributes of p1 :", p1.__dict__)
    print("p1 name :", getattr(p1, "name"))
    print("p1 age :", getattr(p1, "age"))
    print("p1 email :", getattr(p1, "email"))

    print("type of p2 :", type(p2))
    print("addr of p2 :", id(p2))
    print("attributes of p2 :", p2.__dict__)
    print("p2 name :", getattr(p2, "name"))
    print("p2 age :", getattr(p2, "addr"))
    print("p2 email :", getattr(p2, "mobile"))


# function2()


def function3():
    # empty class
    class Person:
        pass

    # p1 and p2 are objects of Person
    p1 = Person()
    p1.name = "James Bond" # setattr(p1, "name", "James Bond")
    p1.age = 65 # setattr(p1, "age", 65)
    p1.email = "james@bond.com" # setattr(p1, "email", "james@bond.com")

    p2 = Person()
    p2.name = "Superman" # setattr(p2, "name", "Superman")
    p2.addr = "Crypton" # setattr(p2, "addr", "Crypton")
    p2.mobile = "1234567890" # setattr(p2, "mobile", "1234567890")

    print("type of p1 :", type(p1))
    print("addr of p1 :", id(p1))
    print("attributes of p1 :", p1.__dict__)
    print("p1 name :", p1.name)
    print("p1 age :", p1.age)
    print("p1 email :", p1.email)

    print("type of p2 :", type(p2))
    print("addr of p2 :", id(p2))
    print("attributes of p2 :", p2.__dict__)
    print("p2 name :", p2.name)
    print("p2 age :", p2.addr)
    print("p2 email :", p2.mobile)


# function3()


def function4():
    class Person:
        # special method -- initializer -- fixed name i.e. __init__()
        # method is auto called when any object is created
        def __init__(self):
            print("addr of self: ", id(self))
            self.name = ""
            self.age = 0
            self.addr = ""

    p1 = Person()
    p1.name = "James Bond"
    p1.age = 65
    p1.addr = "London"
    # p1.email = "james@bond.com"
    print("addr of p1: ", id(p1))
    print("attrs of p1: ", p1.__dict__)
    p2 = Person()
    p2.name = "Superman"
    p2.age = 60
    p2.addr = "Crypton"
    # p2.mobile = "1234567890"
    print("addr of p2: ", id(p2))
    print("attrs of p2: ", p2.__dict__)


# function4()


def function5():
    class Person:
        # special method -- initializer -- fixed name i.e. __init__()
        # method is auto called when any object is created
        def __init__(self, name, age, addr):
            self.name = name
            self.age = age
            self.addr = addr

    p1 = Person("James Bond", 65, "London")
    print("p1 attrs :", p1.__dict__)
    print("p1 name :", p1.name)
    print("p1 age :", p1.age)
    print("p1 addr :", p1.addr)

    p2 = Person("Superman", 60, "Crypton")
    print("p2 attrs :", p2.__dict__)
    print("p2 name :", p2.name)
    print("p2 age :", p2.age)
    print("p2 addr :", p2.addr)


# function5()


def function6():
    class Person:
        """
        attributes:
            name: str -- name of person (alphabetical)
            age: int -- age of person (0 <= age <= 100)
            addr: str -- addr if person (alphabetical city name)
        methods:
            __init__()
            display()
        """
        def __init__(self, name, age, addr):
            self.name = name
            self.age = age
            self.addr = addr

        # facilitator method-1
        def display(self):
            print("name :", self.name)
            print("age :", self.age)
            print("addr :", self.addr)

        # facilitator method-2
        # if person is eligible for voting, then display "eligible" message
        # else "not eligible" message
        def can_vote(self):
            if self.age >= 18:
                print("person is eligible for voting")
            else:
                print("person is not eligible for voting")

    p1 = Person("James Bond", 65, "London")
    print("p1 attrs :", p1.__dict__)
    p1.display()
    p1.can_vote()
    print("-" * 40)
    p2 = Person("Superman", 12, "Crypton")
    print("p2 attrs :", p2.__dict__)
    p2.display()
    p2.can_vote()


# function6()


def function7():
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
    print("p1 attrs :", p1.__dict__)
    p1.display()
    p1.can_vote()
    print("-" * 40)
    p2 = Person("Superman", 12, "Crypton")
    # p2.age = -4 # wrong value can be set (possible, because attributes are directly accessible -- public)
    # p2.__age = -4 # private attr __age is not accessible outside -- here it can create a new attribute
    print("p2 attrs :", p2.__dict__)
    p2.display()
    p2.can_vote()


function7()
