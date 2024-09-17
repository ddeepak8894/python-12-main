# Metaclass -- type

# class Person:
#     pass

Person = type('Person', (), {'display': lambda self: print("Person.display() called")})
p1 = Person()
print(Person)
print(type(p1))
p1.display()

