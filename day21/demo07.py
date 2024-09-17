
class LowercaseAttrMeta(type):
    def __new__(cls, name, bases, class_dict):
        print("class name :", name)
        print("bases :", bases)
        print("class dict :", class_dict)
        for attr_name in class_dict:
            if not attr_name.islower():
                raise TypeError(f"Attr {attr_name} is not in lowercase.")
        return super().__new__(cls, name, bases, class_dict)

class Person(metaclass=LowercaseAttrMeta):
    name = "Nilesh"
    age = 41

    def display(cls):
        print(f"Name: {cls.name}, Age: {cls.age}")


p1 = Person()
print(type(p1))
p1.display()
