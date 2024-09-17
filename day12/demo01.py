
class Base1:
    def method(self):
        print("Base1.method() called.")


class Base2:
    def method(self):
        print("Base2.method() called.")


class Derived(Base1, Base2):
    def display(self):
        print("attrs: ", self.__dict__) # list of all attrs in obj
        print("attrs & methods: ", dir(self)) # list of all attrs and methods in the class
        super().method()
        # super(Base2, self).display() # Error: object class doesn't have display()


d = Derived()
# d.method()
d.display()

print("Derived: MRO =", Derived.mro())


