import abc


# ABC = Abstract Base Class
class Animal(abc.ABC):
    def __init__(self, name):
        self._name = name

    # this method must be implemented by derived class.
    # usually empty in abstract base class.
    @abc.abstractmethod
    def sound(self):
        pass


class Dog(Animal):
    def sound(self):
        print(f"Dog {self._name} bark...")


class Cat(Animal):
    def sound(self):
        print(f"Cat {self._name} meow...")


# a1 = Animal() # TypeError: Can't instantiate abstract class Animal without an implementation for abstract method 'sound'
# a1.sound()

d1 = Dog("Tommy")
d1.sound() # Dog bark...

c1 = Cat("Lucy")
c1.sound()
