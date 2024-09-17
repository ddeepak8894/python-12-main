
class Base1:
    pass


class Base2:
    pass


class Derived1(Base1, Base2):
    pass


class Derived2(Derived1):
    pass


class Derived3(Derived1):
    pass


print("base classes of Derived1 :", Derived1.__bases__)
print("base classes of Derived2 :", Derived2.__bases__)

print("derived classes of Derived1 :", Derived1.__subclasses__())
print("derived classes of Base2 :", Base2.__subclasses__())
print("derived classes of dict :", dict.__subclasses__())

d2 = Derived2()
print("type of d2 :", type(d2))
print("d2 isinstace of Derived3 :", isinstance(d2, Derived3)) # False
print("d2 isinstace of Derived2 :", isinstance(d2, Derived2)) # True
print("d2 isinstace of Derived1 :", isinstance(d2, Derived1)) # True
    # every Derived2 is a Derived1
print("d2 isinstace of Base1 :", isinstance(d2, Base1)) # True
    # every Derived2 is a Base1

print("Derived2 issubclass of Derived1 :", issubclass(Derived2, Derived1)) # True
print("Derived2 issubclass of Base1 :", issubclass(Derived2, Base1)) # True
print("Derived1 issubclass of Derived2 :", issubclass(Derived1, Derived2)) # False
print("bool issubclass of int :", issubclass(bool, int)) # True
